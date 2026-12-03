
"""SKAB_V1 shared evaluation module.

Positive class: anomaly = 1.
Primary aggregation: pooled confusion counts.
No point adjustment or label-based prediction correction.
"""

from pathlib import Path
import importlib.util

import numpy as np
import pandas as pd

from sklearn.metrics import (
    matthews_corrcoef,
    average_precision_score,
    roc_auc_score
)


def safe_divide(numerator, denominator):
    return (
        float(numerator / denominator)
        if denominator != 0 else np.nan
    )


def validate_binary(values, name):

    values = np.asarray(values)

    if values.ndim != 1 or len(values) == 0:
        raise ValueError(f"Invalid vector: {name}")

    if not np.isin(values, [0, 1]).all():
        raise ValueError(f"Non-binary values: {name}")

    return values.astype(int)


def binary_metrics(y_true, y_pred, y_score=None):

    y = validate_binary(y_true, "y_true")
    p = validate_binary(y_pred, "y_pred")

    if len(y) != len(p):
        raise ValueError("Unequal vector lengths")

    tp = int(np.sum((y == 1) & (p == 1)))
    tn = int(np.sum((y == 0) & (p == 0)))
    fp = int(np.sum((y == 0) & (p == 1)))
    fn = int(np.sum((y == 1) & (p == 0)))

    f1 = safe_divide(2 * tp, 2 * tp + fp + fn)
    f1_normal = safe_divide(2 * tn, 2 * tn + fp + fn)

    precision = safe_divide(tp, tp + fp)
    recall = safe_divide(tp, tp + fn)
    specificity = safe_divide(tn, tn + fp)

    far = 100 * safe_divide(fp, fp + tn)
    mar = 100 * safe_divide(fn, fn + tp)

    result = {
        "n_samples": len(y),
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "F1": f1,
        "FAR_pct": far,
        "MAR_pct": mar,
        "F1_official_rounded": round(f1, 2),
        "FAR_official_rounded": round(far, 2),
        "MAR_official_rounded": round(mar, 2),
        "precision": precision,
        "recall": recall,
        "specificity": specificity,
        "F1_macro": (f1 + f1_normal) / 2,
        "accuracy": (tp + tn) / len(y),
        "balanced_accuracy": (recall + specificity) / 2,
        "MCC": float(matthews_corrcoef(y, p)),
        "anomaly_prevalence": float(y.mean()),
        "average_precision": np.nan,
        "ROC_AUC": np.nan
    }

    if y_score is not None:

        score = np.asarray(y_score, dtype=float)

        if score.ndim != 1 or len(score) != len(y):
            raise ValueError("Invalid anomaly score vector")

        if not np.isfinite(score).all():
            raise ValueError("Non-finite anomaly scores")

        if len(np.unique(y)) == 2:

            result["average_precision"] = float(
                average_precision_score(y, score)
            )

            result["ROC_AUC"] = float(
                roc_auc_score(y, score)
            )

    return result


def evaluate_predictions(
    predictions,
    data_dir,
    manifest,
    scenario,
    split,
    require_full_coverage=True
):

    if split not in ("validation", "test"):
        raise ValueError("Evaluation requires validation or test")

    data_dir = Path(data_dir)

    required = {"experiment", "row_id", "y_pred"}

    if not required.issubset(predictions.columns):
        raise ValueError("Missing prediction columns")

    predictions = predictions.copy()

    if predictions.empty:
        raise ValueError("Empty predictions")

    row_ids = pd.to_numeric(
        predictions["row_id"], errors="raise"
    )

    if not np.isfinite(row_ids).all():
        raise ValueError("Non-finite row IDs")

    if not (row_ids == np.floor(row_ids)).all():
        raise ValueError("Row IDs must be integers")

    predictions["row_id"] = row_ids.astype(int)

    if predictions.duplicated(
        ["experiment", "row_id"]
    ).any():
        raise ValueError("Duplicate prediction keys")

    selected = manifest.loc[
        (manifest["scenario"] == scenario) &
        (manifest["split"] == split)
    ]

    if selected.empty:
        raise ValueError("Invalid scenario or split")

    truth_frames = []

    for row in selected.itertuples(index=False):

        df = pd.read_csv(
            data_dir / row.experiment,
            sep=";"
        )

        start = int(row.start_row)
        end = int(row.end_row_exclusive)

        part = df.iloc[start:end]

        truth_frames.append(pd.DataFrame({
            "experiment": row.experiment,
            "row_id": np.arange(start, end),
            "datetime": pd.to_datetime(
                part["datetime"]
            ).to_numpy(),
            "y_true": part["anomaly"].to_numpy(),
            "changepoint": part["changepoint"].to_numpy()
        }))

    truth = pd.concat(
        truth_frames, ignore_index=True
    )

    allowed_columns = [
        "experiment", "row_id", "y_pred"
    ]

    if "y_score" in predictions.columns:
        allowed_columns.append("y_score")

    joined = truth.merge(
        predictions[allowed_columns],
        on=["experiment", "row_id"],
        how="outer",
        validate="one_to_one",
        indicator=True
    )

    if (joined["_merge"] == "right_only").any():
        raise ValueError("Predictions outside allowed partition")

    covered = joined["_merge"] == "both"

    if require_full_coverage and not covered.all():
        raise ValueError("Incomplete prediction coverage")

    evaluated = joined.loc[covered].copy()

    if evaluated.empty:
        raise ValueError("No valid predictions")

    evaluated = evaluated.sort_values(
        ["experiment", "row_id"]
    )

    per_experiment = []

    for experiment, expected in truth.groupby(
        "experiment", sort=True
    ):

        group = evaluated.loc[
            evaluated["experiment"] == experiment
        ]

        record = {
            "experiment": experiment,
            "expected_rows": len(expected),
            "evaluated_rows": len(group),
            "coverage_pct": 100 * len(group) / len(expected)
        }

        if len(group):

            record.update(binary_metrics(
                group["y_true"],
                group["y_pred"],
                group["y_score"]
                if "y_score" in group else None
            ))

        per_experiment.append(record)

    pooled = binary_metrics(
        evaluated["y_true"],
        evaluated["y_pred"],
        evaluated["y_score"]
        if "y_score" in evaluated else None
    )

    pooled.update({
        "scenario": scenario,
        "split": split,
        "expected_rows": len(truth),
        "evaluated_rows": len(evaluated),
        "coverage_pct": 100 * len(evaluated) / len(truth),
        "expected_experiments": truth["experiment"].nunique(),
        "evaluated_experiments": evaluated["experiment"].nunique()
    })

    per_experiment = pd.DataFrame(per_experiment)

    pooled["F1_mean_experiment"] = (
        per_experiment["F1"].mean()
    )

    pooled["F1_std_experiment"] = (
        per_experiment["F1"].std(ddof=0)
    )

    pooled["F1_worst_experiment"] = (
        per_experiment["F1"].min()
    )

    return pooled, per_experiment, evaluated


def temporal_metrics(true_cp, predicted_cp):
    """Official SKAB changepoint metrics.

    Inputs: matching lists of binary pandas Series
    indexed by chronological timestamps.
    """

    if len(true_cp) != len(predicted_cp) or not len(true_cp):
        raise ValueError("Invalid experiment lists")

    for true, pred in zip(true_cp, predicted_cp):

        if not isinstance(true.index, pd.DatetimeIndex):
            raise ValueError("DatetimeIndex required")

        if not true.index.equals(pred.index):
            raise ValueError("Temporal indices differ")

        if not true.index.is_monotonic_increasing:
            raise ValueError("Unsorted timestamps")

        if true.index.has_duplicates:
            raise ValueError("Duplicate timestamps")

        validate_binary(true.to_numpy(), "true_cp")
        validate_binary(pred.to_numpy(), "predicted_cp")

    source = Path(__file__).with_name(
        "SKAB_V1_official_metrics.py"
    )

    spec = importlib.util.spec_from_file_location(
        "skab_v1_official_metrics", source
    )

    official = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(official)

    kwargs = {
        "window_width": "60s",
        "anomaly_window_destination": "righter",
        "verbose": False
    }

    add = official.chp_score(
        true_cp, predicted_cp,
        metric="average_time", **kwargs
    )

    nab = official.chp_score(
        true_cp, predicted_cp,
        metric="nab", **kwargs
    )

    return {"ADD_official": add, "NAB_official": nab}
