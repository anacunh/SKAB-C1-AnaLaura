
# =============================================================================
# SESSÃO 21/21 — SKAB_05
# TAREFA 10 — ENCERRAMENTO CIENTÍFICO DEFINITIVO
# FINAL AUDIT | SCIENTIFIC CONSOLIDATION | REPRODUCIBILITY
# =============================================================================

from google.colab import drive
from pathlib import Path
from datetime import datetime, timezone
from IPython.display import display

import os
import json
import time
import hashlib
import platform
import importlib.metadata
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

START_T10 = time.perf_counter()

drive.mount("/content/drive")

# =============================================================================
# 1. CONFIGURAÇÕES
# =============================================================================

BASE_T10 = Path(
    "/content/drive/MyDrive/Tópicos Especiais IA"
)

IND_T10 = BASE_T10 / "IA_Geofisica_SKAB_AnaLaura"
ROOT_T10 = IND_T10 / "SKAB_05"

DOC_T10 = ROOT_T10 / "07_Documentacao"
AUDIT_T10 = ROOT_T10 / "01_Auditoria"
RESULTS_T10 = ROOT_T10 / "05_Resultados" / "T10_Final"
FIG_T10 = ROOT_T10 / "06_Figuras" / "T10_Final"

for folder in [
    DOC_T10, AUDIT_T10, RESULTS_T10, FIG_T10
]:
    folder.mkdir(parents=True, exist_ok=True)

EFFECTIVE_SIGNATURE_T10 = (
    "2d2b0aa27f276a31643a57db47916f574"
    "f25124aaa7ac7465fc82becdee93247"
)

PREPARATION_SIGNATURE_T10 = (
    "4631bf0fac1ec0a55b5ccda746f3241fd"
    "8dc552b74ca0042898e87ea89b45378"
)

DEVELOPMENT_SIGNATURE_T10 = (
    "ba23c444ad7480250efd80cbdcc12ccf"
    "7a3933f07c179772814efd6342e4292f"
)

PRIMARY_T10 = "C01"
N_TEST_T10 = 7935
N_CANDIDATES_T10 = 17

PRODUCTS_T10 = []
CHECKS_T10 = {}
HASH_CACHE_T10 = {}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none",
    "savefig.dpi": 300
})

# =============================================================================
# 2. FUNÇÕES DE AUDITORIA
# =============================================================================

def section_t10(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78, flush=True)


def sha256_t10(path):

    h = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(
            lambda: file.read(1024 * 1024), b""
        ):
            h.update(chunk)

    return h.hexdigest()


def digest_t10(info):

    if isinstance(info, dict):
        return info["sha256"]

    return str(info)


def signature_t10(obj):

    return hashlib.sha256(
        json.dumps(
            obj,
            sort_keys=True,
            ensure_ascii=False,
            allow_nan=False
        ).encode("utf-8")
    ).hexdigest()


def read_json_t10(path):

    assert path.is_file(), path

    return json.loads(
        path.read_text(encoding="utf-8")
    )


def verify_t10(path, expected):

    path = Path(path).resolve()

    assert path.is_file(), (
        f"Arquivo ausente: {path}"
    )

    expected = digest_t10(expected)

    if str(path) not in HASH_CACHE_T10:

        HASH_CACHE_T10[str(path)] = (
            sha256_t10(path)
        )

    assert HASH_CACHE_T10[str(path)] == expected, (
        f"Hash divergente: {path}"
    )

    return path


def register_t10(path):

    assert path.is_file(), path

    if path not in PRODUCTS_T10:
        PRODUCTS_T10.append(path)


def save_csv_t10(df, path):

    temporary = path.with_suffix(
        path.suffix + ".tmp"
    )

    df.to_csv(temporary, index=False)
    os.replace(temporary, path)

    register_t10(path)


def save_json_t10(obj, path):

    temporary = path.with_suffix(
        path.suffix + ".tmp"
    )

    temporary.write_text(
        json.dumps(
            obj,
            indent=4,
            ensure_ascii=False,
            allow_nan=False,
            default=lambda x: (
                x.item()
                if isinstance(x, np.generic)
                else str(x)
            )
        ),
        encoding="utf-8"
    )

    os.replace(temporary, path)
    register_t10(path)


def save_text_t10(content, path):

    temporary = path.with_suffix(
        path.suffix + ".tmp"
    )

    temporary.write_text(
        content,
        encoding="utf-8"
    )

    os.replace(temporary, path)
    register_t10(path)


def check_t10(name, condition):

    condition = bool(condition)

    CHECKS_T10[name] = condition

    print(
        f"[{'OK' if condition else 'FALHA'}] {name}",
        flush=True
    )

    assert condition, (
        f"Verificação reprovada: {name}"
    )


def save_figure_t10(fig, stem):

    for extension in ["png", "svg"]:

        path = FIG_T10 / (
            f"SKAB_05_T10_{stem}.{extension}"
        )

        fig.savefig(
            path,
            bbox_inches="tight",
            facecolor="white",
            dpi=300
        )

        register_t10(path)

    plt.show()
    plt.close(fig)


def extract_check_counts_t10(record, checks_path):

    # Compatibilidade com os diferentes formatos
    # históricos dos registros científicos.

    if (
        "checks_passed" in record
        and "checks_total" in record
    ):

        return (
            int(record["checks_passed"]),
            int(record["checks_total"])
        )

    if checks_path.is_file():

        frame = pd.read_csv(checks_path)

        for column in [
            "Resultado", "result", "status",
            "passed", "approved", "success"
        ]:

            if column in frame.columns:

                values = (
                    frame[column]
                    .astype(str)
                    .str.strip()
                    .str.lower()
                )

                approved = values.isin([
                    "aprovada", "aprovado",
                    "passed", "pass", "ok",
                    "true", "1", "success"
                ])

                return (
                    int(approved.sum()),
                    len(frame)
                )

    raise ValueError(
        "Não foi possível recuperar as verificações: "
        f"{checks_path}"
    )


section_t10("SKAB_05 — TAREFA 10")

print("Sessão: 21/21")
print("Protocolo: SKAB_V1")
print("Cenário: B")
print("Processamento: CPU")
print("Tempo estimado: 1–5 minutos")
print("Novos treinamentos: Não")
print("Novas inferências: Não")
print("Encerramento científico definitivo")

# =============================================================================
# 3. AUDITORIA DAS NOVE TAREFAS
# =============================================================================

section_t10("1. AUDITORIA DAS TAREFAS DA SKAB_05")

RECORDS_T10 = {}
TASK_ROWS_T10 = []
INVENTORY_T10 = {}

EXPECTED_CHECKS_T10 = {
    2: 22,
    3: 31,
    4: 44,
    5: 39,
    6: 42,
    7: 48,
    8: 37,
    9: 47
}

TASK_NAMES_T10 = {
    1: "Protocol and development recovery",
    2: "Candidate selection and freezing",
    3: "Model restoration and verification",
    4: "Causal test preparation",
    5: "Classical machine learning",
    6: "Deep learning",
    7: "Calibration and ensembles",
    8: "Temporal metrics and robustness",
    9: "External benchmark comparison",
    10: "Scientific closure"
}

for task in range(1, 10):

    task_start = time.perf_counter()

    record_path = DOC_T10 / (
        f"SKAB_05_T{task:02d}_record.json"
    )

    record = read_json_t10(record_path)

    assert record["status"] == "completed", (
        f"Tarefa {task} não concluída."
    )

    checks_path = AUDIT_T10 / (
        f"SKAB_05_T{task:02d}_checks.csv"
    )

    passed, total = extract_check_counts_t10(
        record, checks_path
    )

    assert total > 0
    assert passed == total

    if task in EXPECTED_CHECKS_T10:

        assert total == EXPECTED_CHECKS_T10[task]

    assert isinstance(record["products"], dict)

    for relative, digest in record["products"].items():

        path = verify_t10(
            ROOT_T10 / relative,
            digest
        )

        key = str(path.relative_to(ROOT_T10))

        if key in INVENTORY_T10:

            assert (
                INVENTORY_T10[key]["sha256"]
                == digest_t10(digest)
            )

            INVENTORY_T10[key]["source_tasks"].append(
                task
            )

        else:

            INVENTORY_T10[key] = {
                "relative_path": key,
                "sha256": digest_t10(digest),
                "bytes": path.stat().st_size,
                "extension": path.suffix,
                "source_tasks": [task],
                "hash_verified": True
            }

    record_digest = sha256_t10(record_path)

    relative_record = str(
        record_path.relative_to(ROOT_T10)
    )

    HASH_CACHE_T10[
        str(record_path.resolve())
    ] = record_digest

    INVENTORY_T10[relative_record] = {
        "relative_path": relative_record,
        "sha256": record_digest,
        "bytes": record_path.stat().st_size,
        "extension": ".json",
        "source_tasks": [task],
        "hash_verified": True
    }

    elapsed_seconds = record.get("elapsed_seconds")

    if elapsed_seconds is None:

        if record.get("elapsed_minutes") is not None:

            elapsed_seconds = (
                60 * float(record["elapsed_minutes"])
            )

        elif record.get("elapsed_min") is not None:

            elapsed_seconds = (
                60 * float(record["elapsed_min"])
            )

    TASK_ROWS_T10.append({
        "session": "SKAB_05",
        "task": task,
        "task_name": TASK_NAMES_T10[task],
        "status": "completed",
        "checks_passed": passed,
        "checks_total": total,
        "registered_products": len(record["products"]),
        "record_included": True,
        "elapsed_seconds": elapsed_seconds,
        "audit_seconds": time.perf_counter() - task_start
    })

    RECORDS_T10[task] = record

    print(
        f"[OK] T{task:02d} | "
        f"{passed}/{total} verificações | "
        f"{len(record['products'])} produtos registrados."
    )

TASK_AUDIT_T10 = pd.DataFrame(
    TASK_ROWS_T10
)

PREVIOUS_CHECKS_T10 = int(
    TASK_AUDIT_T10["checks_total"].sum()
)

check_t10(
    "nine_previous_tasks_completed",
    len(RECORDS_T10) == 9
)

check_t10(
    "all_previous_checks_passed",
    TASK_AUDIT_T10["checks_passed"].eq(
        TASK_AUDIT_T10["checks_total"]
    ).all()
)

check_t10(
    "338_previous_checks_recovered",
    PREVIOUS_CHECKS_T10 == 338
)

check_t10(
    "all_registered_previous_products_verified",
    len(INVENTORY_T10) > 0
    and all(
        row["hash_verified"]
        for row in INVENTORY_T10.values()
    )
)

display(TASK_AUDIT_T10)

save_csv_t10(
    TASK_AUDIT_T10,
    AUDIT_T10 / "SKAB_05_T10_task_audit.csv"
)

# =============================================================================


# 4. AUDITORIA HISTÓRICA DAS SESSÕES SKAB — CORRIGIDA
# =============================================================================

section_t10("2. RECUPERAÇÃO DAS CINCO SESSÕES SKAB")

import urllib.request
import subprocess

HISTORICAL_ROWS_T10 = []
HISTORICAL_RECORDS_T10 = {}

HISTORICAL_CACHE_T10 = (
    AUDIT_T10 / "T10_Historical_Evidence"
)

HISTORICAL_CACHE_T10.mkdir(
    parents=True,
    exist_ok=True
)

# =============================================================================
# 2.1 SKAB_01 — ESTRUTURA HISTÓRICA ESPECÍFICA
# =============================================================================

print("\nRecuperando SKAB_01 — protocolo compartilhado.")

SKAB01_COMMIT_T10 = (
    "1b293efa4dc668d55e73b2f3c95879d94f0429a1"
)

SKAB01_REPOSITORY_T10 = (
    "https://github.com/anacunh/SKAB-C1-AnaLaura"
)

SKAB01_RAW_BASE_T10 = (
    "https://raw.githubusercontent.com/"
    "anacunh/SKAB-C1-AnaLaura/"
    + SKAB01_COMMIT_T10
    + "/"
)

SKAB01_EXPECTED_FILES_T10 = {

    "scientific_report":
        "docs/SKAB_01_Relatorio_Cientifico.md",

    "task_register":
        "docs/SKAB_01_task_register.csv",

    "partition_lock":
        "protocol/SKAB_V1_partition_lock.json",

    "protocol_configuration":
        "protocol/SKAB_V1_protocol_config.json",

    "scenario_B_manifest":
        "protocol/SKAB_V1_B_split_manifest.csv",

    "evaluation_module":
        "evaluation/SKAB_V1_evaluation.py",

    "metric_lock":
        "evaluation/SKAB_V1_metric_lock.json",

    "metric_tests":
        "evaluation/SKAB_V1_metric_tests.csv",

    "shared_package_reference":
        "shared_package_reference/README.md",

    "notebook":
        "notebooks/"
        "SKAB_01_Protocolo_Compartilhado_V1.ipynb"

}

SKAB01_EVIDENCE_T10 = {}

for role, repository_path in (
    SKAB01_EXPECTED_FILES_T10.items()
):

    destination = (
        HISTORICAL_CACHE_T10
        / "SKAB_01"
        / repository_path
    )

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    source_url = (
        SKAB01_RAW_BASE_T10
        + repository_path
    )

    request = urllib.request.Request(

        source_url,

        headers={
            "User-Agent": "SKAB-C1-Scientific-Audit"
        }

    )

    # Recuperação pública a partir do commit
    # histórico original, sem autenticação.

    last_error = None

    for attempt in range(3):

        try:

            with urllib.request.urlopen(
                request,
                timeout=30
            ) as response:

                payload = response.read()

            assert len(payload) > 0

            last_error = None

            break

        except Exception as error:

            last_error = error

            if attempt < 2:

                time.sleep(2)

    if last_error is not None:

        raise RuntimeError(

            "Não foi possível recuperar "
            f"{repository_path} do commit histórico."

        ) from last_error

    # Se houver evidência recuperada em execução
    # anterior, exige identidade de conteúdo.

    if destination.exists():

        assert destination.read_bytes() == payload, (
            "Evidência histórica divergente: "
            f"{destination}"
        )

    else:

        temporary = destination.with_suffix(
            destination.suffix + ".tmp"
        )

        temporary.write_bytes(payload)

        os.replace(temporary, destination)

    evidence_hash = sha256_t10(destination)

    register_t10(destination)

    HASH_CACHE_T10[
        str(destination.resolve())
    ] = evidence_hash

    SKAB01_EVIDENCE_T10[role] = {

        "repository_path":
            repository_path,

        "source_url":
            source_url,

        "commit_sha":
            SKAB01_COMMIT_T10,

        "local_path":
            destination.relative_to(
                ROOT_T10
            ).as_posix(),

        "sha256":
            evidence_hash,

        "bytes":
            destination.stat().st_size,

        "source_type":
            "pinned_historical_GitHub_commit"

    }

    print(
        f"[OK] SKAB_01 | {role}"
    )

check_t10(
    "SKAB01_ten_historical_artifacts_recovered",
    len(SKAB01_EVIDENCE_T10) == 10
)

# =============================================================================
# 2.2 VALIDAÇÃO DO REGISTRO HISTÓRICO DA SKAB_01
# =============================================================================

skab01_register_path = (

    ROOT_T10

    / SKAB01_EVIDENCE_T10[
        "task_register"
    ]["local_path"]

)

SKAB01_REGISTER_T10 = pd.read_csv(
    skab01_register_path,
    sep=None,
    engine="python",
    encoding="utf-8-sig"
)

assert len(SKAB01_REGISTER_T10) > 0

print("\nRegistro histórico da SKAB_01:")

display(SKAB01_REGISTER_T10)

import unicodedata

def normalize_history_t10(value):

    normalized = unicodedata.normalize(
        "NFKD",
        str(value).strip().lower()
    )

    return "".join(
        char
        for char in normalized
        if not unicodedata.combining(char)
    )


column_mapping_t10 = {

    normalize_history_t10(column): column

    for column in SKAB01_REGISTER_T10.columns

}

status_column_t10 = None

for possibility in [

    "status",
    "situacao",
    "estado",
    "resultado",
    "task_status"

]:

    if possibility in column_mapping_t10:

        status_column_t10 = (
            column_mapping_t10[possibility]
        )

        break

assert status_column_t10 is not None, (
    "Coluna de situação não identificada no "
    "registro histórico da SKAB_01. Colunas: "
    + str(SKAB01_REGISTER_T10.columns.tolist())
)

accepted_status_t10 = {

    "concluida",
    "concluido",
    "concluidas",
    "concluidos",
    "completed",
    "complete",
    "done",
    "finalizada",
    "finalizado",
    "aprovada",
    "aprovado",
    "executada",
    "executado",
    "ok",
    "100%",
    "concluida e aprovada",
    "concluido e aprovado"

}

normalized_status_t10 = (

    SKAB01_REGISTER_T10[
        status_column_t10
    ].map(normalize_history_t10)

)

completed_mask_t10 = (

    normalized_status_t10.isin(
        accepted_status_t10
    )

    | normalized_status_t10.str.match(

        r"^(conclu[i]?d[ao]|completed|"
        r"finalizad[ao]|aprovad[ao])\b",

        na=False

    )

)


# Validação explícita do registro histórico real.

assert "task" in SKAB01_REGISTER_T10.columns

historical_tasks_t10 = pd.to_numeric(
    SKAB01_REGISTER_T10["task"],
    errors="raise"
).astype(int)

assert len(SKAB01_REGISTER_T10) == 10

assert historical_tasks_t10.is_unique

assert set(historical_tasks_t10) == set(
    range(1, 11)
)

historical_status_by_task_t10 = dict(

    zip(
        historical_tasks_t10,
        normalized_status_t10
    )

)

# Oito tarefas formalmente concluídas.

assert all(

    historical_status_by_task_t10[task]
    == "concluida"

    for task in range(1, 9)

)

# T09: conclusão computacional, com envio
# ainda pendente na versão histórica.

assert (

    historical_status_by_task_t10[9]

    ==

    "computacionalmente concluida; envio pendente"

)

# T10: documentação preparada antes da publicação.

assert (

    historical_status_by_task_t10[10]

    ==

    "documentacao preparada; publicacao pendente"

)

N_SKAB01_COMPLETED_T10 = 8

N_SKAB01_COMPUTATIONAL_COMPLETED_T10 = 9

# A publicação histórica é evidenciada pelo
# próprio commit fixado e pelos arquivos recuperados.

SKAB01_PUBLICATION_EVIDENCE_T10 = (

    len(SKAB01_EVIDENCE_T10) == 10

    and "scientific_report" in SKAB01_EVIDENCE_T10

    and "notebook" in SKAB01_EVIDENCE_T10

    and "task_register" in SKAB01_EVIDENCE_T10

)

print("[OK] Oito tarefas formalmente concluídas.")

print("[OK] T09 computacionalmente concluída.")

print("[INFO] Envio histórico a terceiros não verificado.")

print("[OK] T10: documentação histórica recuperada.")

print("[OK] Publicação comprovada pelo commit original.")

check_t10(

    "SKAB01_historical_task_register_valid",

    len(historical_status_by_task_t10) == 10

    and SKAB01_PUBLICATION_EVIDENCE_T10

)

# =============================================================================
# 2.3 VALIDAÇÃO DOS DOCUMENTOS DO PROTOCOLO
# =============================================================================

for role in [

    "partition_lock",
    "protocol_configuration",
    "metric_lock"

]:

    evidence = SKAB01_EVIDENCE_T10[role]

    document = read_json_t10(
        ROOT_T10 / evidence["local_path"]
    )

    assert isinstance(document, dict)

    assert len(document) > 0

check_t10(
    "SKAB01_protocol_and_metric_documents_valid",
    True
)

skab01_notebook = read_json_t10(

    ROOT_T10 /

    SKAB01_EVIDENCE_T10[
        "notebook"
    ]["local_path"]

)

check_t10(
    "SKAB01_historical_notebook_valid",
    isinstance(
        skab01_notebook.get("cells"),
        list
    )
    and len(skab01_notebook["cells"]) > 0
)

# =============================================================================
# 2.4 COMPARAÇÃO COM O PROTOCOLO LOCAL
# =============================================================================

COMMON_ROOT_T10 = (

    BASE_T10 /

    "00_Dados_e_Protocolos_Comuns_SKAB" /

    "03_Protocolos_Experimentais" /

    "SKAB_V1"

)

SKAB01_LOCAL_MATCHES_T10 = []

for role in [

    "partition_lock",
    "protocol_configuration",
    "scenario_B_manifest",
    "evaluation_module",
    "metric_lock"

]:

    evidence = SKAB01_EVIDENCE_T10[role]

    filename = Path(
        evidence["repository_path"]
    ).name

    local_candidate = (
        COMMON_ROOT_T10 / filename
    )

    local_exists = local_candidate.is_file()

    local_hash = (

        sha256_t10(local_candidate)

        if local_exists

        else None

    )

    identical = (

        local_exists

        and local_hash == evidence["sha256"]

    )

    if local_exists:

        HASH_CACHE_T10[
            str(local_candidate.resolve())
        ] = local_hash

    SKAB01_LOCAL_MATCHES_T10.append({

        "role": role,

        "filename": filename,

        "historical_sha256":
            evidence["sha256"],

        "local_path":
            str(local_candidate),

        "local_exists":
            local_exists,

        "local_sha256":
            local_hash,

        "byte_identical":
            bool(identical)

    })

SKAB01_MATCHES_DF_T10 = pd.DataFrame(
    SKAB01_LOCAL_MATCHES_T10
)

display(SKAB01_MATCHES_DF_T10)

save_csv_t10(

    SKAB01_MATCHES_DF_T10,

    AUDIT_T10 /

    "SKAB_05_T10_SKAB01_protocol_comparison.csv"

)

# O protocolo histórico publicado pode ter
# diferenças de representação em relação ao
# pacote local atual.
#
# A identidade de cada arquivo é documentada,
# sem presumir equivalência binária integral.
#
# O protocolo efetivamente usado na SKAB_05
# continua protegido pelos hashes anteriores.

check_t10(
    "SKAB01_local_protocol_comparison_documented",
    len(SKAB01_MATCHES_DF_T10) == 5
)

# =============================================================================
# 2.5 MANIFESTO DE EVIDÊNCIAS DA SKAB_01
# =============================================================================

skab01_evidence_manifest = {

    "session": "SKAB_01",

    "session_number": 17,

    "repository":
        SKAB01_REPOSITORY_T10,

    "historical_commit":
        SKAB01_COMMIT_T10,

    "status": "completed",

    "completed_tasks":
        N_SKAB01_COMPLETED_T10,

    "computationally_completed_tasks": N_SKAB01_COMPUTATIONAL_COMPLETED_T10,

    "historical_tasks_registered": 10,

    "historical_publication_verified": SKAB01_PUBLICATION_EVIDENCE_T10,

    "historical_external_delivery_verified": False,

    "historical_artifacts":
        SKAB01_EVIDENCE_T10,

    "local_protocol_comparison":
        SKAB01_LOCAL_MATCHES_T10,

    "source_type":
        "pinned_historical_publication",

    "original_local_session_directory_required":
        False,

    "original_task_JSON_records_recovered":
        False,

    "historical_task_register_verified":
        True,

    "full_historical_product_audit":
        False,

    "original_source_files_modified":
        False,

    "limitations": [

        "SKAB_01 was organized differently "
        "from later sessions.",

        "The historical public repository "
        "was used at its original commit.",

        "The historical register and scientific "
        "report were recovered instead of "
        "inventing a task-level JSON record.",

        "Published and current local protocol "
        "files were compared by SHA-256.",

        "This is a historical evidence recovery, "
        "not a full original SKAB_01 re-audit."

    ]

}

skab01_manifest_path = (

    AUDIT_T10 /

    "SKAB_05_T10_SKAB01_historical_evidence.json"

)

save_json_t10(

    skab01_evidence_manifest,

    skab01_manifest_path

)

HISTORICAL_RECORDS_T10["SKAB_01"] = {

    "path": str(
        skab01_manifest_path.relative_to(
            IND_T10
        )
    ),

    "sha256":
        sha256_t10(skab01_manifest_path),

    "record":
        skab01_evidence_manifest

}

HISTORICAL_ROWS_T10.append({

    "session": "SKAB_01",

    "session_number": 17,

    # Não inventa registros JSON originais.

    "completed_records_recovered": 0,

    "completed_tasks_from_register":
        N_SKAB01_COMPLETED_T10,

    "closing_record":
        skab01_manifest_path.name,

    "closing_record_sha256":
        sha256_t10(skab01_manifest_path),

    "audit_scope":
        "historical_publication_evidence_recovery",

    "evidence_source":
        SKAB01_REPOSITORY_T10,

    "historical_commit":
        SKAB01_COMMIT_T10,

    "historical_artifacts_recovered": 10,

    "closure_status": "completed"

})

print(
    "\n[OK] SKAB_01 recuperada por meio da "
    "publicação histórica original."
)

# =============================================================================
# 2.6 RECUPERAÇÃO DAS SESSÕES SKAB_02 A SKAB_05
# =============================================================================

for session_number in range(2, 6):

    session_name = (
        f"SKAB_{session_number:02d}"
    )

    session_root = (
        IND_T10 / session_name
    )

    assert session_root.is_dir(), (
        f"Diretório ausente: {session_root}"
    )

    session_doc = (
        session_root / "07_Documentacao"
    )

    record_paths = sorted(

        session_doc.glob(
            f"{session_name}_T*_record.json"
        )

    )

    # Se houver diferença na localização
    # dos registros, busca dentro da própria
    # sessão, sem misturar outras sessões.

    if not record_paths:

        record_paths = sorted(

            session_root.rglob(
                f"{session_name}_T*_record.json"
            )

        )

    assert record_paths, (
        f"Registros ausentes: {session_name}"
    )

    completed = []

    for record_path in record_paths:

        # A T10 atual ainda não pode ser usada
        # como evidência de sua própria conclusão.

        if (

            session_number == 5

            and record_path.name
                == "SKAB_05_T10_record.json"

        ):

            continue

        record = read_json_t10(record_path)

        if record.get("status") == "completed":

            completed.append(
                (record_path, record)
            )

    assert completed, (
        f"Nenhum registro concluído: {session_name}"
    )

    # Recupera explicitamente o registro de
    # fechamento, evitando escolher apenas
    # pela ordenação de nomes.

    closing_task = (

        9 if session_number == 5

        else 10

    )

    expected_name = (

        f"{session_name}_"

        f"T{closing_task:02d}_record.json"

    )

    closing_candidates = [

        (path, record)

        for path, record in completed

        if path.name == expected_name

    ]

    assert len(closing_candidates) == 1, (

        f"Registro de fechamento não localizado "
        f"univocamente: {expected_name}"

    )

    closing_path, closing_record = (
        closing_candidates[0]
    )

    closing_hash = sha256_t10(
        closing_path
    )

    HASH_CACHE_T10[
        str(closing_path.resolve())
    ] = closing_hash

    HISTORICAL_RECORDS_T10[session_name] = {

        "path": str(
            closing_path.relative_to(
                IND_T10
            )
        ),

        "sha256": closing_hash,

        "record": closing_record

    }

    HISTORICAL_ROWS_T10.append({

        "session": session_name,

        "session_number":
            16 + session_number,

        "completed_records_recovered":
            len(completed),

        "completed_tasks_from_register":
            None,

        "closing_record":
            closing_path.name,

        "closing_record_sha256":
            closing_hash,

        "audit_scope":
            "historical_record_recovery",

        "evidence_source":
            "Google Drive",

        "historical_commit":
            None,

        "historical_artifacts_recovered":
            len(completed),

        "closure_status": (

            "completed"

            if session_number < 5

            else "closure_in_progress"

        )

    })

    print(

        f"[OK] {session_name} | "

        f"{len(completed)} registros concluídos | "

        f"{closing_path.name}"

    )

HISTORICAL_T10 = pd.DataFrame(
    HISTORICAL_ROWS_T10
)

check_t10(
    "five_SKAB_session_histories_recovered",
    len(HISTORICAL_T10) == 5
    and HISTORICAL_T10["session"].is_unique
)

# =============================================================================
# 2.7 PRESERVAÇÃO DO CONGELAMENTO DA SKAB_04
# =============================================================================

record04_final_t10 = (
    HISTORICAL_RECORDS_T10["SKAB_04"]["record"]
)

check_t10(
    "SKAB04_development_inventory_frozen",
    record04_final_t10[
        "development_inventory_frozen"
    ] is True
)

check_t10(
    "SKAB04_development_signature_preserved",
    record04_final_t10[
        "development_signature"
    ] == DEVELOPMENT_SIGNATURE_T10
)

check_t10(
    "SKAB04_did_not_authorize_early_test",
    record04_final_t10[
        "test_evaluation_authorized"
    ] is False
    and record04_final_t10[
        "test_loaded"
    ] is False
)

for relative, digest in (
    record04_final_t10["products"].items()
):

    verify_t10(

        IND_T10 / "SKAB_04" / relative,

        digest

    )

check_t10(
    "SKAB04_closing_products_verified",
    True
)

save_csv_t10(

    HISTORICAL_T10,

    AUDIT_T10 /

    "SKAB_05_T10_historical_session_audit.csv"

)

display(HISTORICAL_T10)

print(
    "\n[OK] Recuperação histórica das cinco "
    "sessões SKAB concluída."
)

# =============================================================================


# 5. ASSINATURAS EXPERIMENTAIS
# =============================================================================

section_t10("3. INTEGRIDADE DO CONGELAMENTO EXPERIMENTAL")

lock_path_t10 = (
    DOC_T10 /
    "SKAB_05_T03_effective_evaluation_lock.json"
)

config_path_t10 = (
    DOC_T10 /
    "SKAB_05_T04_test_configuration.json"
)

LOCK_T10 = read_json_t10(lock_path_t10)

CONFIG_T10 = read_json_t10(config_path_t10)

lock_payload_t10 = {

    key: value

    for key, value in LOCK_T10.items()

    if key not in {
        "evaluation_signature",
        "status"
    }

}

config_payload_t10 = {

    key: value

    for key, value in CONFIG_T10.items()

    if key != "test_preparation_signature"

}

check_t10(
    "effective_evaluation_signature_valid",
    signature_t10(lock_payload_t10)
    == EFFECTIVE_SIGNATURE_T10
)

check_t10(
    "test_preparation_signature_valid",
    signature_t10(config_payload_t10)
    == PREPARATION_SIGNATURE_T10
)

check_t10(
    "primary_candidate_C01_preserved",
    LOCK_T10["primary_candidate"] == "C01"
)

SPECS_T10 = LOCK_T10["candidate_specs"]

check_t10(
    "seventeen_frozen_candidate_specifications",
    len(SPECS_T10) == 17
)

check_t10(
    "test_based_model_selection_prohibited",
    LOCK_T10["evaluation_rules"][
        "test_based_model_selection"
    ] is False
)

check_t10(
    "test_based_threshold_selection_prohibited",
    LOCK_T10["evaluation_rules"][
        "test_based_threshold_selection"
    ] is False
)

print("Assinatura do desenvolvimento:")
print(DEVELOPMENT_SIGNATURE_T10)

print("\nAssinatura da avaliação definitiva:")
print(EFFECTIVE_SIGNATURE_T10)

print("\nAssinatura da preparação do teste:")
print(PREPARATION_SIGNATURE_T10)

# =============================================================================
# 6. RECUPERAÇÃO DOS RESULTADOS DEFINITIVOS
# =============================================================================

section_t10("4. RESULTADOS CIENTÍFICOS DEFINITIVOS")

def previous_table_t10(task, folder, stem):

    relative = (
        f"05_Resultados/{folder}/"
        f"SKAB_05_T{task:02d}_{stem}.csv"
    )

    path = verify_t10(
        ROOT_T10 / relative,
        RECORDS_T10[task]["products"][relative]
    )

    return pd.read_csv(path)


GLOBAL_T10 = previous_table_t10(
    7,
    "T07_Combined",
    "all_global_results"
)

EXPERIMENTS_T10 = previous_table_t10(
    7,
    "T07_Combined",
    "all_experiment_results"
)

ARTICLE_T10 = previous_table_t10(
    9,
    "T09_Benchmark",
    "integrated_article_results"
)

ROBUSTNESS_T10 = previous_table_t10(
    8,
    "T08_Robustness",
    "robustness_summary"
)

BOOTSTRAP_CI_T10 = previous_table_t10(
    8,
    "T08_Robustness",
    "bootstrap_CI95"
)

PAIRED_T10 = previous_table_t10(
    8,
    "T08_Robustness",
    "paired_bootstrap"
)

TEMPORAL_T10 = previous_table_t10(
    9,
    "T09_Benchmark",
    "internal_temporal_results"
)

POINT_BENCH_T10 = previous_table_t10(
    9,
    "T09_Benchmark",
    "official_pointwise_benchmark"
)

TEMP_BENCH_T10 = previous_table_t10(
    9,
    "T09_Benchmark",
    "official_temporal_benchmark"
)

CANDIDATE_IDS_T10 = set(SPECS_T10)

for frame in [
    GLOBAL_T10,
    ARTICLE_T10,
    ROBUSTNESS_T10,
    TEMPORAL_T10
]:

    assert len(frame) == 17

    assert frame["candidate_id"].is_unique

    assert set(frame["candidate_id"]) == (
        CANDIDATE_IDS_T10
    )

check_t10(
    "all_final_result_tables_aligned",
    True
)

check_t10(
    "complete_experimental_evaluation",
    len(EXPERIMENTS_T10) == 119
    and EXPERIMENTS_T10[
        "experiment"
    ].nunique() == 7
    and not EXPERIMENTS_T10.duplicated(
        ["candidate_id", "experiment"]
    ).any()
)

check_t10(
    "all_candidates_evaluated_on_7935_observations",
    GLOBAL_T10["n_samples"].eq(7935).all()
    and GLOBAL_T10["coverage_pct"].eq(100).all()
)

check_t10(
    "119_confidence_intervals_preserved",
    len(BOOTSTRAP_CI_T10) == 119
)

check_t10(
    "112_paired_metric_comparisons_preserved",
    len(PAIRED_T10) == 112
)

check_t10(
    "all_340_external_contextual_comparisons_preserved",
    RECORDS_T10[9][
        "total_contextual_comparisons"
    ] == 340
)

# =============================================================================
# 7. AUDITORIA DAS PREDIÇÕES DEFINITIVAS
# =============================================================================

section_t10("5. INTEGRIDADE DAS 134.895 PREDIÇÕES")

PREDICTION_ROWS_T10 = []
SEEN_CANDIDATES_T10 = set()

for task in [5, 6, 7]:

    prediction_lock_path = DOC_T10 / (
        f"SKAB_05_T{task:02d}_prediction_lock.json"
    )

    prediction_lock = read_json_t10(
        prediction_lock_path
    )

    assert prediction_lock[
        "evaluation_signature"
    ] == EFFECTIVE_SIGNATURE_T10

    assert prediction_lock[
        "test_preparation_signature"
    ] == PREPARATION_SIGNATURE_T10

    for cid, info in (
        prediction_lock["prediction_files"].items()
    ):

        assert cid not in SEEN_CANDIDATES_T10

        path = verify_t10(
            ROOT_T10 / info["path"],
            info["sha256"]
        )

        # Recupera as predições já existentes.
        # Nenhum modelo é carregado ou executado.

        frame = pd.read_csv(
            path,
            usecols=[
                "candidate_id",
                "row_position",
                "experiment",
                "row_index",
                "probability",
                "prediction"
            ]
        )

        assert len(frame) == 7935

        assert frame["candidate_id"].eq(cid).all()

        assert frame["experiment"].nunique() == 7

        assert not frame.duplicated(
            ["experiment", "row_index"]
        ).any()

        np.testing.assert_array_equal(
            frame["row_position"].to_numpy(),
            np.arange(7935)
        )

        assert np.isfinite(
            frame["probability"]
        ).all()

        assert frame["probability"].between(
            0, 1
        ).all()

        assert frame["prediction"].isin(
            [0, 1]
        ).all()

        alignment = frame[[
            "experiment", "row_index"
        ]].reset_index(drop=True)

        if not SEEN_CANDIDATES_T10:

            REFERENCE_ALIGNMENT_T10 = alignment.copy()

        else:

            pd.testing.assert_frame_equal(
                alignment,
                REFERENCE_ALIGNMENT_T10
            )

        SEEN_CANDIDATES_T10.add(cid)

        PREDICTION_ROWS_T10.append({

            "candidate_id": cid,

            "source_task": task,

            "relative_path": info["path"],

            "sha256": info["sha256"],

            "observations": len(frame),

            "experiments":
                frame["experiment"].nunique(),

            "alignment_verified": True,

            "hash_verified": True,

            "new_inference_performed": False

        })

        print(
            f"[OK] {cid} | "
            f"{len(frame):,} predições preservadas."
        )

PREDICTION_AUDIT_T10 = pd.DataFrame(
    PREDICTION_ROWS_T10
)

check_t10(
    "all_seventeen_prediction_files_preserved",
    SEEN_CANDIDATES_T10 == CANDIDATE_IDS_T10
)

check_t10(
    "134895_prediction_records_verified",
    int(
        PREDICTION_AUDIT_T10[
            "observations"
        ].sum()
    ) == 134895
)

check_t10(
    "identical_evaluation_alignment_across_candidates",
    PREDICTION_AUDIT_T10[
        "alignment_verified"
    ].all()
)

save_csv_t10(
    PREDICTION_AUDIT_T10,
    AUDIT_T10 /
    "SKAB_05_T10_prediction_integrity.csv"
)

# =============================================================================
# 8. CONSOLIDAÇÃO FINAL DO ARTIGO
# =============================================================================

section_t10("6. CONSOLIDAÇÃO DOS RESULTADOS PARA O ARTIGO")

FINAL_RESULTS_T10 = ARTICLE_T10.copy()

FINAL_RESULTS_T10["F1_test_minus_validation_pp"] = (

    100 * (

        FINAL_RESULTS_T10["F1"]
        - FINAL_RESULTS_T10["validation_F1"]

    )

)

FINAL_RESULTS_T10["observed_test_rank_F1"] = (

    FINAL_RESULTS_T10["F1"]
    .rank(
        method="min",
        ascending=False
    )
    .astype(int)

)

FINAL_RESULTS_T10["interpretation_role"] = np.where(

    FINAL_RESULTS_T10["primary_candidate"].eq(True),

    "prespecified_primary_candidate",

    "prespecified_secondary_or_reference_candidate"

)

FINAL_RESULTS_T10[
    "retrospective_selection_performed"
] = False

FINAL_RESULTS_T10 = FINAL_RESULTS_T10.sort_values(
    "observed_test_rank_F1"
).reset_index(drop=True)

GLOBAL_MAP_T10 = GLOBAL_T10.set_index(
    "candidate_id"
)

FINAL_MAP_T10 = FINAL_RESULTS_T10.set_index(
    "candidate_id"
)

ROBUST_MAP_T10 = ROBUSTNESS_T10.set_index(
    "candidate_id"
)

check_t10(
    "final_metrics_identical_to_original_results",

    np.allclose(

        FINAL_MAP_T10["F1"].sort_index(),

        GLOBAL_MAP_T10["F1"].sort_index(),

        atol=1e-10,
        rtol=0

    )
)

check_t10(
    "single_prespecified_primary_candidate",
    FINAL_RESULTS_T10.loc[
        FINAL_RESULTS_T10[
            "primary_candidate"
        ].eq(True),
        "candidate_id"
    ].tolist() == ["C01"]
)

check_t10(
    "best_observed_F1_distinct_from_primary",
    FINAL_RESULTS_T10.iloc[0][
        "candidate_id"
    ] == "C14"
)

check_t10(
    "no_external_superiority_claim",
    not FINAL_RESULTS_T10[
        "external_superiority_claim_allowed"
    ].any()
)

check_t10(
    "no_retrospective_model_selection",
    not FINAL_RESULTS_T10[
        "retrospective_selection_performed"
    ].any()
)

save_csv_t10(
    FINAL_RESULTS_T10,
    RESULTS_T10 /
    "SKAB_05_T10_final_article_results.csv"
)

save_csv_t10(
    EXPERIMENTS_T10,
    RESULTS_T10 /
    "SKAB_05_T10_final_experiment_results.csv"
)

display(
    FINAL_RESULTS_T10[[
        "candidate_id",
        "model_name",
        "validation_F1",
        "F1",
        "F1_test_minus_validation_pp",
        "F1_macro",
        "FAR_pct",
        "MAR_pct",
        "NAB_Standard",
        "primary_candidate"
    ]].round(6)
)

# =============================================================================
# 9. MELHORES RESULTADOS POR CRITÉRIO
# =============================================================================

section_t10("7. SÍNTESE MULTICRITÉRIO")

# As referências triviais são mantidas no conjunto
# completo, mas excluídas da síntese de melhores
# classificadores candidatos à aplicação.

TRAINED_T10 = FINAL_RESULTS_T10.loc[
    ~FINAL_RESULTS_T10["candidate_id"].str.startswith(
        "R"
    )
].copy()

METRIC_DIRECTIONS_T10 = {

    "F1": "max",

    "F1_macro": "max",

    "MCC": "max",

    "ROC_AUC": "max",

    "AP": "max",

    "FAR_pct": "min",

    "MAR_pct": "min",

    "Brier": "min",

    "LogLoss": "min",

    "ECE": "min",

    "experiment_F1_mean": "max",

    "experiment_F1_min": "max",

    "F1_deletion_range": "min",

    "NAB_Standard": "max",

    "NAB_LowFP": "max",

    "NAB_LowFN": "max"

}

BEST_ROWS_T10 = []

for metric, direction in (
    METRIC_DIRECTIONS_T10.items()
):

    values = TRAINED_T10[metric].dropna()

    assert len(values) > 0

    best_value = (

        values.max()
        if direction == "max"
        else values.min()

    )

    winners = TRAINED_T10.loc[
        np.isclose(
            TRAINED_T10[metric],
            best_value,
            atol=1e-12,
            rtol=0
        )
    ]

    for _, row in winners.iterrows():

        BEST_ROWS_T10.append({

            "metric": metric,

            "optimization_direction":
                direction,

            "candidate_id":
                row["candidate_id"],

            "model_name":
                row["model_name"],

            "observed_value":
                float(best_value),

            "references_excluded": True,

            "descriptive_only": True,

            "primary_candidate_reselected": False

        })

BEST_T10 = pd.DataFrame(
    BEST_ROWS_T10
)

check_t10(
    "sixteen_performance_criteria_documented",
    BEST_T10["metric"].nunique() == 16
)

save_csv_t10(
    BEST_T10,
    RESULTS_T10 /
    "SKAB_05_T10_multicriteria_summary.csv"
)

display(BEST_T10.round(6))

# =============================================================================
# 10. ACHADOS CIENTÍFICOS
# =============================================================================

section_t10("8. CONTRIBUIÇÕES CIENTÍFICAS")

rf_t10 = FINAL_MAP_T10.loc["C01"]
cnn_t10 = FINAL_MAP_T10.loc["C14"]
ens_t10 = FINAL_MAP_T10.loc["C09"]
weighted_t10 = FINAL_MAP_T10.loc["C07"]

cnn_pair_t10 = PAIRED_T10.loc[

    PAIRED_T10["candidate_id"].eq("C14")

    & PAIRED_T10["metric"].eq("F1")

].iloc[0]

ens_pair_t10 = PAIRED_T10.loc[

    PAIRED_T10["candidate_id"].eq("C09")

    & PAIRED_T10["metric"].eq("F1")

].iloc[0]

positive_pairs_t10 = PAIRED_T10.loc[

    PAIRED_T10["metric"].eq("F1")

    & PAIRED_T10["CI95_lower"].gt(0)

]

external_best_f1_t10 = float(

    POINT_BENCH_T10.loc[
        ~POINT_BENCH_T10[
            "theoretical_reference"
        ],
        "F1"
    ].max()

)

external_best_nab_t10 = float(

    TEMP_BENCH_T10.loc[
        ~TEMP_BENCH_T10[
            "theoretical_reference"
        ],
        "NAB_Standard"
    ].max()

)

FINDINGS_T10 = [

    {

        "finding_id": "F01",

        "topic": "Generalization",

        "finding":

            "The prespecified Random Forest "
            f"obtained validation F1={rf_t10['validation_F1']:.6f} "
            f"and test F1={rf_t10['F1']:.6f}. "
            "Its reduction demonstrates limited "
            "transfer across independent experiments.",

        "source": "T07/T09"

    },

    {

        "finding_id": "F02",

        "topic": "Neural performance",

        "finding":

            "The optimized CNN1D achieved the highest "
            f"observed test F1={cnn_t10['F1']:.6f}, "
            "while the prespecified primary candidate "
            "remained Random Forest.",

        "source": "T06/T07/T09"

    },

    {

        "finding_id": "F03",

        "topic": "Paired uncertainty",

        "finding":

            f"The CNN1D minus RF F1 difference was "
            f"{cnn_pair_t10['observed_difference']:.6f}, "
            "with exploratory paired cluster-bootstrap "
            "95% CI "
            f"[{cnn_pair_t10['CI95_lower']:.6f}, "
            f"{cnn_pair_t10['CI95_upper']:.6f}]. "
            "No multiplicity adjustment was applied.",

        "source": "T08"

    },

    {

        "finding_id": "F04",

        "topic": "Experimental robustness",

        "finding":

            "The optimized CNN1D maintained a pooled "
            "F1 range after individual experiment "
            "exclusion of "
            f"{ROBUST_MAP_T10.loc['C14', 'F1_deletion_range']:.6f}.",

        "source": "T08"

    },

    {

        "finding_id": "F05",

        "topic": "Ensemble complementarity",

        "finding":

            f"ENS04 achieved F1={ens_t10['F1']:.6f}, "
            "exceeding both constituent classifiers "
            "on the same test partition. Its paired "
            "comparison with RF remained uncertain, "
            "with a 95% interval including zero.",

        "source": "T07/T08"

    },

    {

        "finding_id": "F06",

        "topic": "Probability calibration",

        "finding":

            "Isotonic calibration did not improve "
            "test Brier score, LogLoss or ECE for "
            "either RF or LSTM. Changes in binary "
            "classification performance depended on "
            "the resulting operating point.",

        "source": "T07"

    },

    {

        "finding_id": "F07",

        "topic": "Probabilistic quality",

        "finding":

            "Weighted LSTM achieved "
            f"Brier={weighted_t10['Brier']:.6f}, "
            f"LogLoss={weighted_t10['LogLoss']:.6f} "
            f"and ECE={weighted_t10['ECE']:.6f}.",

        "source": "T07/T09"

    },

    {

        "finding_id": "F08",

        "topic": "Temporal performance",

        "finding":

            "The optimized CNN1D obtained "
            f"NAB Standard={cnn_t10['NAB_Standard']:.2f} "
            "using rising edges of anomaly predictions "
            "and a 60-second right-sided window.",

        "source": "T08/T09"

    },

    {

        "finding_id": "F09",

        "topic": "Event detection",

        "finding":

            "ENS04 detected all seven observed "
            "anomaly episodes within 60 seconds. "
            "This episode-level result is distinct "
            "from changepoint detection performance.",

        "source": "T08"

    },

    {

        "finding_id": "F10",

        "topic": "Predictive uncertainty",

        "finding":

            "Predictive entropy was generally "
            "higher for incorrect predictions "
            "among trained configurations, but "
            "error discrimination varied substantially "
            "across models.",

        "source": "T08"

    },

    {

        "finding_id": "F11",

        "topic": "External benchmark",

        "finding":

            "The highest observed internal test F1 "
            "was numerically above the highest "
            "reported external leaderboard F1 by "
            f"{100*(cnn_t10['F1']-external_best_f1_t10):.2f} pp. "
            "No competitive superiority is inferred "
            "because protocol equivalence was not established.",

        "source": "T09"

    },

    {

        "finding_id": "F12",

        "topic": "Protocol preservation",

        "finding":

            "All 17 frozen configurations and their "
            "134895 predictions were preserved without "
            "test-based reselection or threshold optimization.",

        "source": "T03–T10"

    }

]

FINDINGS_DF_T10 = pd.DataFrame(
    FINDINGS_T10
)

check_t10(
    "twelve_scientific_findings_documented",
    len(FINDINGS_DF_T10) == 12
)

check_t10(
    "three_positive_exploratory_F1_intervals",
    set(
        positive_pairs_t10["candidate_id"]
    ) == {"C14", "C03", "C02"}
)

check_t10(
    "ensemble_uncertainty_preserved",
    ens_pair_t10["CI95_lower"] <= 0
    <= ens_pair_t10["CI95_upper"]
)

save_csv_t10(
    FINDINGS_DF_T10,
    RESULTS_T10 /
    "SKAB_05_T10_scientific_findings.csv"
)

for finding in FINDINGS_T10:

    print(
        "\n" + finding["finding_id"]
        + " — " + finding["topic"]
    )

    print(finding["finding"])

# =============================================================================
# 11. LIMITAÇÕES METODOLÓGICAS
# =============================================================================

section_t10("9. LIMITAÇÕES METODOLÓGICAS")

LIMITATIONS_T10 = [

    (
        "L01",
        "Experimental sample",
        "Only seven reserved experiments were available "
        "for final evaluation."
    ),

    (
        "L02",
        "Exploratory data analysis",
        "The reserved experiment files were inspected "
        "during initial descriptive EDA. The evaluation "
        "is therefore not strictly blind."
    ),

    (
        "L03",
        "Validation reuse",
        "The development-validation partition was reused "
        "for multiple model comparisons and improvements."
    ),

    (
        "L04",
        "Model selection",
        "The highest observed test score must not be "
        "interpreted as retrospective authorization "
        "to replace the prespecified primary candidate."
    ),

    (
        "L05",
        "Bootstrap uncertainty",
        "Cluster-bootstrap intervals are conditional on "
        "the fitted models and their fixed predictions."
    ),

    (
        "L06",
        "Multiple comparisons",
        "Paired bootstrap comparisons are exploratory "
        "and were not adjusted for multiplicity."
    ),

    (
        "L07",
        "Training variability",
        "Uncertainty from repeated neural initialization "
        "and model retraining is not fully characterized."
    ),

    (
        "L08",
        "Calibration",
        "Probability calibration may fail to transfer "
        "across independent experiments."
    ),

    (
        "L09",
        "Temporal detection",
        "Changepoint alarms were derived from rising "
        "edges of binary anomaly-state predictions."
    ),

    (
        "L10",
        "Episode detection",
        "Episode detection delay is conditional on "
        "detected episodes and must be interpreted "
        "alongside the number of missed episodes."
    ),

    (
        "L11",
        "Predictive uncertainty",
        "Binary predictive entropy does not isolate "
        "epistemic uncertainty."
    ),

    (
        "L12",
        "Selective prediction",
        "Risk-coverage analysis is retrospective "
        "and does not define a deployed rejection rule."
    ),

    (
        "L13",
        "Interpretability",
        "SHAP explanations are model-specific, depend "
        "on the background distribution and do not "
        "establish physical causality."
    ),

    (
        "L14",
        "Robustness scope",
        "Experimental robustness does not constitute "
        "a complete sensor-noise, missing-sensor "
        "or distribution-shift stress test."
    ),

    (
        "L15",
        "External benchmark",
        "External algorithms were not reproduced under "
        "the same experimental partition and supervision."
    ),

    (
        "L16",
        "External source version",
        "Published benchmark values were archived, "
        "but the upstream Git commit was not pinned."
    ),

    (
        "L17",
        "Application domain",
        "SKAB experimental results do not independently "
        "establish performance in field-scale petroleum "
        "production systems."
    ),

    (
        "L18",
        "Joint C1-C2 analysis",
        "A direct supervised-unsupervised comparison "
        "requires the verified C2 results under the "
        "common experimental protocol."
    ),

    (
        "L19",
        "Scenario scope",
        "The final C1 results consolidated here refer "
        "to Scenario B; they do not constitute an "
        "independent final evaluation of Scenario A."
    )

]

LIMITATIONS_DF_T10 = pd.DataFrame(

    LIMITATIONS_T10,

    columns=[
        "limitation_id",
        "topic",
        "description"
    ]

)

check_t10(
    "scientific_limitations_documented",
    len(LIMITATIONS_DF_T10) == 19
)

save_csv_t10(
    LIMITATIONS_DF_T10,
    DOC_T10 /
    "SKAB_05_T10_methodological_limitations.csv"
)

display(LIMITATIONS_DF_T10)

# =============================================================================
# 12. FIGURA 01 — VALIDAÇÃO VERSUS TESTE
# =============================================================================

section_t10("10. FIGURAS DE ENCERRAMENTO")

plot_t10 = FINAL_RESULTS_T10.sort_values(
    "F1",
    ascending=True
).reset_index(drop=True)

fig, ax = plt.subplots(
    figsize=(10, 9)
)

positions = np.arange(
    len(plot_t10)
)

for i, row in plot_t10.iterrows():

    ax.plot(

        [row["validation_F1"], row["F1"]],

        [i, i],

        color="#a7a7a7",

        linewidth=1.5,

        zorder=1

    )

ax.scatter(

    plot_t10["validation_F1"],

    positions,

    s=45,

    color="#245b82",

    label="Development validation",

    zorder=3

)

ax.scatter(

    plot_t10["F1"],

    positions,

    s=45,

    color="#369478",

    label="Reserved test",

    zorder=3

)

ax.set_yticks(positions)

ax.set_yticklabels(

    plot_t10["candidate_id"]

    + " — "

    + plot_t10["model_name"]

)

ax.set_xlim(0.35, 1.02)

ax.set_xlabel(
    "Anomaly F1-score"
)

ax.legend(
    frameon=False,
    loc="lower right"
)

ax.grid(
    axis="x",
    alpha=0.2
)

fig.tight_layout()

save_figure_t10(
    fig,
    "F01_validation_test_generalization"
)

# =============================================================================
# 13. FIGURA 02 — SÍNTESE DE F1 COM IC95
# =============================================================================

fig, ax = plt.subplots(
    figsize=(10, 9)
)

for i, row in plot_t10.iterrows():

    color = (

        "#245b82"
        if row["candidate_id"] == "C01"

        else "#369478"
        if row["candidate_id"] == "C14"

        else "#777777"

    )

    ax.hlines(

        i,

        row["F1_CI95_lower"],

        row["F1_CI95_upper"],

        color=color,

        linewidth=2

    )

    ax.scatter(

        row["F1"],

        i,

        s=40,

        color=color,

        zorder=3

    )

ax.set_yticks(positions)

ax.set_yticklabels(

    plot_t10["candidate_id"]

    + " — "

    + plot_t10["model_name"]

)

ax.set_xlim(0, 1.03)

ax.set_xlabel(
    "Test F1-score and cluster-bootstrap 95% CI"
)

ax.grid(
    axis="x",
    alpha=0.2
)

fig.tight_layout()

save_figure_t10(
    fig,
    "F02_final_F1_uncertainty"
)

# =============================================================================
# 14. FIGURA 03 — EQUILÍBRIO OPERACIONAL
# =============================================================================

fig, ax = plt.subplots(
    figsize=(9, 7)
)

category_colors_t10 = {

    "Classical": "#245b82",

    "Neural": "#369478",

    "Calibrated": "#8055a3",

    "Ensemble": "#c9823b",

    "Reference": "#999999"

}

for category, rows in (
    FINAL_RESULTS_T10.groupby("category")
):

    ax.scatter(

        rows["FAR_pct"],

        rows["MAR_pct"],

        s=65,

        color=category_colors_t10.get(
            category, "#777777"
        ),

        label=category,

        edgecolor="white",

        linewidth=0.6

    )

    for _, row in rows.iterrows():

        ax.annotate(

            row["candidate_id"],

            (
                row["FAR_pct"],
                row["MAR_pct"]
            ),

            xytext=(5, 4),

            textcoords="offset points",

            fontsize=8

        )

ax.set_xlim(-4, 108)
ax.set_ylim(-4, 106)

ax.set_xlabel(
    "False alarm rate (%)"
)

ax.set_ylabel(
    "Missed alarm rate (%)"
)

ax.legend(frameon=False)

ax.grid(alpha=0.2)

fig.tight_layout()

save_figure_t10(
    fig,
    "F03_final_operating_points"
)

# =============================================================================
# 15. FIGURA 04 — MATRIZ DE F1 EXPERIMENTAL
# =============================================================================

experiment_matrix_t10 = EXPERIMENTS_T10.pivot(

    index="candidate_id",

    columns="experiment",

    values="F1"

).reindex(

    index=FINAL_RESULTS_T10[
        "candidate_id"
    ]

)

assert experiment_matrix_t10.shape == (
    17, 7
)

assert not experiment_matrix_t10.isna().any().any()

fig, ax = plt.subplots(
    figsize=(11, 9)
)

image = ax.imshow(

    experiment_matrix_t10.to_numpy(),

    cmap="viridis",

    vmin=0,

    vmax=1,

    aspect="auto"

)

ax.set_xticks(
    np.arange(7)
)

ax.set_xticklabels(

    experiment_matrix_t10.columns,

    rotation=30,

    ha="right"

)

ax.set_yticks(
    np.arange(17)
)

ax.set_yticklabels(

    experiment_matrix_t10.index

)

for i in range(17):

    for j in range(7):

        value = experiment_matrix_t10.iloc[i, j]

        ax.text(

            j, i,

            f"{value:.2f}",

            ha="center",

            va="center",

            fontsize=8,

            color=(
                "white"
                if value < 0.5
                else "black"
            )

        )

fig.colorbar(

    image,

    ax=ax,

    label="Anomaly F1-score"

)

fig.tight_layout()

save_figure_t10(
    fig,
    "F04_final_experiment_heatmap"
)

# =============================================================================
# 16. INVENTÁRIO DOS PRODUTOS
# =============================================================================

section_t10("11. INVENTÁRIO CIENTÍFICO")

INVENTORY_ROWS_T10 = []

for key, info in sorted(
    INVENTORY_T10.items()
):

    row = info.copy()

    row["source_tasks"] = ",".join(
        f"T{task:02d}"
        for task in sorted(
            set(row["source_tasks"])
        )
    )

    row["size_MB"] = (
        row["bytes"] / (1024 ** 2)
    )

    INVENTORY_ROWS_T10.append(row)

INVENTORY_DF_T10 = pd.DataFrame(
    INVENTORY_ROWS_T10
)

N_PREVIOUS_PRODUCTS_T10 = len(
    INVENTORY_DF_T10
)

check_t10(
    "historical_product_inventory_unique",
    INVENTORY_DF_T10[
        "relative_path"
    ].is_unique
)

# A quantidade é recuperada dos manifestos,
# não presumida a partir dos resumos impressos.

print(
    "Produtos científicos anteriores distintos:",
    N_PREVIOUS_PRODUCTS_T10
)

print(
    "Tamanho total dos produtos anteriores (MB):",
    round(
        INVENTORY_DF_T10["size_MB"].sum(),
        3
    )
)

save_csv_t10(

    INVENTORY_DF_T10,

    AUDIT_T10 /
    "SKAB_05_T10_previous_product_inventory.csv"

)

INVENTORY_SUMMARY_T10 = (

    INVENTORY_DF_T10.groupby(
        "extension",
        dropna=False
    )

    .agg(

        files=("relative_path", "count"),

        total_bytes=("bytes", "sum")

    )

    .reset_index()

)

INVENTORY_SUMMARY_T10["total_MB"] = (

    INVENTORY_SUMMARY_T10["total_bytes"]

    / (1024 ** 2)

)

save_csv_t10(

    INVENTORY_SUMMARY_T10,

    AUDIT_T10 /
    "SKAB_05_T10_product_inventory_summary.csv"

)

display(INVENTORY_SUMMARY_T10)

# =============================================================================
# 17. ÍNDICE DE ARQUIVOS DESTINADOS AO ARTIGO
# =============================================================================

section_t10("12. ORGANIZAÇÃO DOS PRODUTOS PARA O ARTIGO")

ARTICLE_INDEX_ROWS_T10 = []

for _, row in INVENTORY_DF_T10.iterrows():

    relative = row["relative_path"]

    if relative.startswith(
        ("05_Resultados/", "06_Figuras/")
    ):

        filename = Path(relative).name

        # Exclui grandes matrizes intermediárias
        # e tabelas de predição individual.

        excluded = any(

            token in filename.lower()

            for token in [
                "prediction",
                "bootstrap_distributions",
                "bootstrap_draw_counts"
            ]

        )

        if (

            not excluded

            and Path(relative).suffix in {
                ".csv", ".svg", ".png"
            }

        ):

            ARTICLE_INDEX_ROWS_T10.append({

                "relative_path": relative,

                "sha256": row["sha256"],

                "source_tasks":
                    row["source_tasks"],

                "file_type":
                    Path(relative).suffix,

                "publication_review_required": True

            })

for path in PRODUCTS_T10:

    relative = str(
        path.relative_to(ROOT_T10)
    )

    if relative.startswith(
        ("05_Resultados/", "06_Figuras/")
    ):

        ARTICLE_INDEX_ROWS_T10.append({

            "relative_path": relative,

            "sha256": sha256_t10(path),

            "source_tasks": "T10",

            "file_type": path.suffix,

            "publication_review_required": True

        })

ARTICLE_INDEX_T10 = pd.DataFrame(
    ARTICLE_INDEX_ROWS_T10
).drop_duplicates(
    "relative_path"
)

check_t10(
    "article_product_index_generated",
    len(ARTICLE_INDEX_T10) > 0
)

save_csv_t10(

    ARTICLE_INDEX_T10,

    DOC_T10 /
    "SKAB_05_T10_article_product_index.csv"

)

# =============================================================================
# 18. AMBIENTE COMPUTACIONAL
# =============================================================================

ENVIRONMENT_T10 = {

    "python": platform.python_version(),

    "platform": platform.platform(),

    "processor": platform.processor(),

    "processing": "CPU",

    "timestamp_utc":
        datetime.now(timezone.utc).isoformat(),

    "packages": {}

}

for package in [

    "numpy",
    "pandas",
    "scipy",
    "scikit-learn",
    "matplotlib",
    "torch",
    "joblib",
    "shap",
    "tsfresh",
    "umap-learn",
    "xgboost"

]:

    try:

        ENVIRONMENT_T10["packages"][package] = (

            importlib.metadata.version(package)

        )

    except importlib.metadata.PackageNotFoundError:

        ENVIRONMENT_T10["packages"][package] = None

save_json_t10(

    ENVIRONMENT_T10,

    DOC_T10 /
    "SKAB_05_T10_computational_environment.json"

)

# =============================================================================
# 19. VERIFICAÇÕES FINAIS DE INTEGRIDADE
# =============================================================================

section_t10("13. AUDITORIA CIENTÍFICA FINAL")

for task in [8, 9]:

    assert RECORDS_T10[task][
        "thresholds_reoptimized"
    ] is False

    assert RECORDS_T10[task][
        "test_based_model_selection"
    ] is False

check_t10(
    "no_test_based_optimization_in_final_analyses",
    True
)

check_t10(
    "no_external_protocol_equivalence_claim",
    RECORDS_T10[9][
        "external_protocol_equivalence_verified"
    ] is False
)

check_t10(
    "no_external_benchmark_reproduction_claim",
    RECORDS_T10[9][
        "external_benchmark_reproduced"
    ] is False
)

check_t10(
    "official_temporal_semantics_verified",
    RECORDS_T10[9][
        "temporal_semantics_verified"
    ] is True
)

check_t10(
    "eight_final_figure_files_generated",
    sum(

        path.suffix in {".png", ".svg"}

        for path in PRODUCTS_T10

    ) == 8
)

check_t10(
    "all_source_artifacts_unchanged",

    all(

        sha256_t10(Path(path)) == digest

        for path, digest in HASH_CACHE_T10.items()

    )

)

CHECKS_DF_T10 = pd.DataFrame([

    {

        "Verificação": name,

        "Resultado":
            "Aprovada" if result else "Reprovada"

    }

    for name, result in CHECKS_T10.items()

])

assert all(CHECKS_T10.values())

N_CHECKS_T10 = len(CHECKS_T10)

TOTAL_CHECKS_T10 = (
    PREVIOUS_CHECKS_T10 + N_CHECKS_T10
)

save_csv_t10(

    CHECKS_DF_T10,

    AUDIT_T10 /
    "SKAB_05_T10_checks.csv"

)

display(CHECKS_DF_T10)

# =============================================================================
# 20. REGISTRO DAS DEZ TAREFAS
# =============================================================================

section_t10("14. ENCERRAMENTO DAS DEZ TAREFAS")

register_path_t10 = (

    DOC_T10 /
    "SKAB_05_T09_task_register.csv"

)

REGISTER_T10 = pd.read_csv(
    register_path_t10
)

assert len(REGISTER_T10) == 10

assert set(
    REGISTER_T10["task"]
) == set(range(1, 11))

REGISTER_T10.loc[
    REGISTER_T10["task"].eq(10),
    "status"
] = "Concluída"

assert REGISTER_T10["status"].eq(
    "Concluída"
).all()

save_csv_t10(

    REGISTER_T10,

    DOC_T10 /
    "SKAB_05_T10_task_register.csv"

)

display(REGISTER_T10)

# =============================================================================
# 21. REGISTRO DE ENCERRAMENTO CIENTÍFICO
# =============================================================================

CLOSURE_T10 = {

    "project": "SKAB-C1-AnaLaura",

    "study": "Supervised anomaly detection",

    "protocol": "SKAB_V1",

    "scenario": "B",

    "session": "SKAB_05",

    "session_number": 21,

    "planned_sessions": 21,

    "completed_sessions": 21,

    "session_progress_pct": 100.0,

    "computational_workflow_progress_pct": 100.0,

    "status": "computational_workflow_completed",

    "development_signature":
        DEVELOPMENT_SIGNATURE_T10,

    "effective_evaluation_signature":
        EFFECTIVE_SIGNATURE_T10,

    "test_preparation_signature":
        PREPARATION_SIGNATURE_T10,

    "training": {

        "experiments": 20,

        "observations": 21805

    },

    "validation": {

        "experiments": 7,

        "observations": 7661

    },

    "reserved_test": {

        "experiments": 7,

        "observations": 7935,

        "anomalous_observations": 2764,

        "normal_observations": 5171,

        "changepoints": 27,

        "observed_anomaly_episodes": 7

    },

    "evaluation": {

        "frozen_configurations": 17,

        "prediction_records": 134895,

        "experiment_evaluations": 119,

        "bootstrap_draws": 5000,

        "bootstrap_evaluations": 85000,

        "confidence_intervals": 119,

        "paired_metric_comparisons": 112,

        "external_contextual_comparisons": 340

    },

    "primary_candidate": {

        "candidate_id": "C01",

        "model": "Random Forest",

        "validation_F1":
            float(rf_t10["validation_F1"]),

        "test_F1":
            float(rf_t10["F1"]),

        "F1_CI95": [

            float(rf_t10["F1_CI95_lower"]),

            float(rf_t10["F1_CI95_upper"])

        ],

        "prespecified": True

    },

    "highest_observed_test_F1": {

        "candidate_id": "C14",

        "model": "Optimized CNN1D",

        "validation_F1":
            float(cnn_t10["validation_F1"]),

        "test_F1":
            float(cnn_t10["F1"]),

        "F1_CI95": [

            float(cnn_t10["F1_CI95_lower"]),

            float(cnn_t10["F1_CI95_upper"])

        ],

        "retrospective_reselection": False

    },

    "best_observed_ensemble": {

        "candidate_id": "C09",

        "model": "ENS04",

        "test_F1":
            float(ens_t10["F1"]),

        "F1_CI95": [

            float(ens_t10["F1_CI95_lower"]),

            float(ens_t10["F1_CI95_upper"])

        ]

    },

    "best_observed_probabilistic_candidate": {

        "candidate_id": "C07",

        "model": "Weighted LSTM",

        "Brier":
            float(weighted_t10["Brier"]),

        "LogLoss":
            float(weighted_t10["LogLoss"]),

        "ECE":
            float(weighted_t10["ECE"])

    },

    "paired_C14_minus_C01": {

        "observed_difference":

            float(
                cnn_pair_t10["observed_difference"]
            ),

        "CI95": [

            float(cnn_pair_t10["CI95_lower"]),

            float(cnn_pair_t10["CI95_upper"])

        ],

        "exploratory": True,

        "multiplicity_adjusted": False

    },

    "external_benchmark": {

        "source": "https://github.com/waico/SKAB",

        "best_reported_F1":
            external_best_f1_t10,

        "best_reported_NAB_Standard":
            external_best_nab_t10,

        "equivalence_verified": False,

        "comparison_type": "contextual",

        "superiority_claim_allowed": False

    },

    "auditing": {

        "historical_SKAB_sessions_recovered": 5,
        "SKAB01_evidence_source": "pinned_historical_publication",
        "SKAB02_to_SKAB05_evidence_source": "local_scientific_records",
        "SKAB01_external_delivery_verified": False,

        "previous_SKAB05_tasks_verified": 9,

        "previous_SKAB05_checks":
            PREVIOUS_CHECKS_T10,

        "T10_checks": N_CHECKS_T10,

        "total_SKAB05_checks":
            TOTAL_CHECKS_T10,

        "distinct_previous_products":
            N_PREVIOUS_PRODUCTS_T10,

        "all_registered_SKAB05_products_verified":
            True,

        "historical_full_reaudit_of_all_sessions":
            False

    },

    "scientific_findings": FINDINGS_T10,

    "methodological_limitations": [

        {

            "id": identifier,

            "topic": topic,

            "description": description

        }

        for identifier, topic, description
        in LIMITATIONS_T10

    ],

    "new_models_trained": 0,

    "new_model_inferences": 0,

    "new_calibrator_fits": 0,

    "thresholds_reoptimized": False,

    "test_based_model_selection": False,

    "raw_test_sensor_data_loaded_in_T10": False,

    "existing_test_predictions_read_in_T10": True,

    "previous_test_results_used": True,

    "primary_candidate_unchanged": True,

    "github_publication_completed": False,

    "joint_C1_C2_comparison_completed": False,

    "manuscript_completed": False,

    "future_deliverables": [

        "Save final notebook in Google Drive.",

        "Publish reviewed SKAB_05 scientific "
        "artifacts to the individual GitHub repository.",

        "Integrate supervised results into "
        "the scientific manuscript.",

        "Compare with verified C2 results "
        "under the common protocol."

    ]

}

save_json_t10(

    CLOSURE_T10,

    DOC_T10 /
    "SKAB_05_T10_scientific_closure.json"

)

# =============================================================================
# 22. RELATÓRIO CIENTÍFICO DEFINITIVO
# =============================================================================

section_t10("15. RELATÓRIO CIENTÍFICO FINAL")

REPORT_T10 = f"""# SKAB_05 — Final scientific report

## Supervised anomaly detection — C1

### Protocol and scope

Protocol: SKAB_V1.

Final evaluation: Scenario B.

The supervised computational workflow comprises
21 planned sessions, including five SKAB sessions.

The present task closes SKAB_05 and the planned
individual computational workflow.

### Experimental partition

- Training: 20 experiments and 21,805 observations.
- Development validation: 7 experiments and 7,661 observations.
- Reserved test: 7 experiments and 7,935 observations.
- Test anomalies: 2,764.
- Test normal observations: 5,171.
- Test changepoints: 27.
- Observed anomaly episodes: 7.

The final evaluation included 17 frozen configurations
and 134,895 prediction records.

### Prespecified primary candidate

The Random Forest remained the prespecified primary
candidate throughout final evaluation.

Validation F1: {rf_t10['validation_F1']:.6f}.

Test F1: {rf_t10['F1']:.6f}.

Experiment-level bootstrap 95% CI:
[{rf_t10['F1_CI95_lower']:.6f},
{rf_t10['F1_CI95_upper']:.6f}].

No retrospective candidate replacement was performed.

### Highest observed test performance

The optimized CNN1D achieved the highest observed
test F1 among the frozen configurations.

Validation F1: {cnn_t10['validation_F1']:.6f}.

Test F1: {cnn_t10['F1']:.6f}.

FAR: {cnn_t10['FAR_pct']:.6f}%.

MAR: {cnn_t10['MAR_pct']:.6f}%.

Experiment-level bootstrap 95% CI:
[{cnn_t10['F1_CI95_lower']:.6f},
{cnn_t10['F1_CI95_upper']:.6f}].

The exploratory paired F1 difference relative to
Random Forest was
{cnn_pair_t10['observed_difference']:.6f},
with a 95% interval of
[{cnn_pair_t10['CI95_lower']:.6f},
{cnn_pair_t10['CI95_upper']:.6f}].

These comparisons are conditional on the fitted
models and are unadjusted for multiplicity.

### Ensemble performance

ENS04 achieved F1={ens_t10['F1']:.6f}.

The ensemble improved upon both constituent
classifiers in the reserved test.

Its exploratory paired interval relative to RF
included zero, indicating substantial uncertainty
in the estimated performance improvement.

### Probabilistic and temporal performance

Weighted LSTM achieved the best observed Brier
score among the evaluated configurations.

Brier: {weighted_t10['Brier']:.6f}.

LogLoss: {weighted_t10['LogLoss']:.6f}.

ECE: {weighted_t10['ECE']:.6f}.

The optimized CNN1D obtained the highest observed
internal NAB Standard score:
{cnn_t10['NAB_Standard']:.2f}.

### External benchmark

The published SKAB leaderboard was used exclusively
for contextual comparison.

The highest reported external F1 was
{external_best_f1_t10:.2f}.

The highest reported external NAB Standard score
was {external_best_nab_t10:.2f}.

Identical experimental partitions, training
supervision and alarm-generation rules were not
established.

No external competitive or statistical superiority
is inferred.

### Reproducibility and auditing

All nine previous SKAB_05 tasks were recovered.

Previous verification count:
{PREVIOUS_CHECKS_T10}.

Closure verification count:
{N_CHECKS_T10}.

Accumulated SKAB_05 verification count:
{TOTAL_CHECKS_T10}.

Distinct previous registered products:
{N_PREVIOUS_PRODUCTS_T10}.

All registered SKAB_05 source products were verified
using SHA-256 hashes.

Historical evidence from five SKAB sessions was recovered.
SKAB_01 was verified through its pinned historical publication.
SKAB_02–05 were recovered through local scientific records.
Historical external delivery of SKAB_01 products was not independently verified. This does not constitute
a new full product-level re-audit of every earlier
session.

No new model training, inference, calibration
or threshold optimization was performed.

### Main scientific findings

"""

for finding in FINDINGS_T10:

    REPORT_T10 += (

        f"**{finding['finding_id']} — "
        f"{finding['topic']}**\n\n"

        f"{finding['finding']}\n\n"

    )

REPORT_T10 += "### Methodological limitations\n\n"

for identifier, topic, description in LIMITATIONS_T10:

    REPORT_T10 += (

        f"- **{identifier} — {topic}:** "

        f"{description}\n"

    )

REPORT_T10 += """

### Final conclusion

The results demonstrate heterogeneous generalization
across classical, neural, calibrated and ensemble
supervised anomaly detection approaches.

The prespecified Random Forest obtained strong
development-validation performance but experienced
a substantial reduction on independent experiments.

The optimized CNN1D exhibited the highest observed
test F1 and promising experimental robustness.

The ENS04 ensemble demonstrated complementary
behavior between classical and neural classifiers.

Different configurations offered different trade-offs
among false alarms, missed anomalies, probabilistic
quality and temporal detection.

The planned individual computational workflow is
closed without retrospective test-based model selection.

Final GitHub publication, manuscript preparation and
the harmonized joint comparison with C2 remain
separate deliverables.
"""

save_text_t10(

    REPORT_T10,

    DOC_T10 /
    "SKAB_05_final_report.md"

)

# =============================================================================
# 23. CONFIGURAÇÃO DEFINITIVA
# =============================================================================

CONFIGURATION_FINAL_T10 = {

    "session": "SKAB_05",

    "task": 10,

    "protocol": "SKAB_V1",

    "scenario": "B",

    "primary_candidate": "C01",

    "effective_evaluation_signature":
        EFFECTIVE_SIGNATURE_T10,

    "test_preparation_signature":
        PREPARATION_SIGNATURE_T10,

    "development_signature":
        DEVELOPMENT_SIGNATURE_T10,

    "candidate_ids":
        sorted(CANDIDATE_IDS_T10),

    "source_hashes":
        HASH_CACHE_T10,

    "historical_closing_records": {

        session: {

            "path": info["path"],

            "sha256": info["sha256"]

        }

        for session, info
        in HISTORICAL_RECORDS_T10.items()

    },

    "processing": "CPU",

    "new_models_trained": 0,

    "new_model_inferences": 0,

    "new_calibrator_fits": 0,

    "thresholds_reoptimized": False,

    "test_based_model_selection": False,

    "raw_test_data_loaded": False,

    "existing_test_predictions_read": True,

    "full_SKAB05_product_audit": True,

    "historical_session_record_audit": True,

    "github_publication_completed": False,

    "scientific_workflow_closed": True

}

save_json_t10(

    CONFIGURATION_FINAL_T10,

    DOC_T10 /
    "SKAB_05_T10_configuration.json"

)

# =============================================================================
register_t10(DOC_T10 / "SKAB_05_T10_corrected_source.py")

# 24. ASSINATURA DO ENCERRAMENTO
# =============================================================================

section_t10("16. ASSINATURA CIENTÍFICA DEFINITIVA")

FINAL_CLOSURE_PAYLOAD_T10 = {

    "protocol": "SKAB_V1",

    "scenario": "B",

    "primary_candidate": "C01",

    "candidate_ids":
        sorted(CANDIDATE_IDS_T10),

    "development_signature":
        DEVELOPMENT_SIGNATURE_T10,

    "effective_evaluation_signature":
        EFFECTIVE_SIGNATURE_T10,

    "test_preparation_signature":
        PREPARATION_SIGNATURE_T10,

    "previous_product_hashes": {

        key: info["sha256"]

        for key, info
        in sorted(INVENTORY_T10.items())

    },

    "closure_product_hashes": {

        str(path.relative_to(ROOT_T10)):

            sha256_t10(path)

        for path in PRODUCTS_T10

    },

    "no_test_based_reselection": True,

    "workflow_completed": True

}

CLOSURE_SIGNATURE_T10 = signature_t10(

    FINAL_CLOSURE_PAYLOAD_T10

)

save_json_t10(

    {

        "closure_signature":
            CLOSURE_SIGNATURE_T10,

        "payload":
            FINAL_CLOSURE_PAYLOAD_T10

    },

    DOC_T10 /
    "SKAB_05_T10_final_integrity_lock.json"

)

print("Assinatura SHA-256 do encerramento:")
print(CLOSURE_SIGNATURE_T10)

# =============================================================================
# 25. REGISTRO FINAL DA T10
# =============================================================================

record_final_t10 = {

    "session": "SKAB_05",

    "session_number": 21,

    "task": 10,

    "protocol": "SKAB_V1",

    "scenario": "B",

    "timestamp_utc":
        datetime.now(timezone.utc).isoformat(),

    "status": "completed",

    "effective_evaluation_signature":
        EFFECTIVE_SIGNATURE_T10,

    "test_preparation_signature":
        PREPARATION_SIGNATURE_T10,

    "development_signature":
        DEVELOPMENT_SIGNATURE_T10,

    "closure_signature":
        CLOSURE_SIGNATURE_T10,

    "tasks_completed": 10,

    "tasks_total": 10,

    "sessions_completed": 21,

    "sessions_total": 21,

    "total_configurations_evaluated": 17,

    "test_observations": 7935,

    "test_experiments": 7,

    "test_prediction_records": 134895,

    "previous_checks": PREVIOUS_CHECKS_T10,

    "checks_passed":
        int(sum(CHECKS_T10.values())),

    "checks_total":
        N_CHECKS_T10,

    "accumulated_checks_passed":
        TOTAL_CHECKS_T10,

    "accumulated_checks_total":
        TOTAL_CHECKS_T10,

    "distinct_previous_products":
        N_PREVIOUS_PRODUCTS_T10,

    "closure_products_including_record":
        len(PRODUCTS_T10) + 1,

    "total_distinct_session_products":

        len(

            set(INVENTORY_T10)

            | {

                str(path.relative_to(ROOT_T10))

                for path in PRODUCTS_T10

            }

            | {

                "07_Documentacao/"
                "SKAB_05_T10_record.json"

            }

        ),

    "scientific_figures": 4,

    "figure_files": 8,

    "scientific_findings": len(FINDINGS_T10),

    "methodological_limitations":
        len(LIMITATIONS_T10),

    "article_index_entries":
        len(ARTICLE_INDEX_T10),

    "primary_candidate": "C01",

    "primary_candidate_F1":
        float(rf_t10["F1"]),

    "best_observed_candidate": "C14",

    "best_observed_F1":
        float(cnn_t10["F1"]),

    "best_observed_ensemble": "C09",

    "best_observed_ensemble_F1":
        float(ens_t10["F1"]),

    "best_observed_probabilistic_candidate":
        "C07",

    "new_models_trained": 0,

    "new_model_inferences": 0,

    "new_calibrator_fits": 0,

    "thresholds_reoptimized": False,

    "test_based_model_selection": False,

    "primary_candidate_unchanged": True,

    "test_loaded": False,

    "existing_test_predictions_read": True,

    "previous_test_results_used": True,

    "scientific_workflow_closed": True,

    "github_publication_completed": False,

    "joint_C1_C2_comparison_completed": False,

    "manuscript_completed": False,

    "products": {

        str(path.relative_to(ROOT_T10)):

            sha256_t10(path)

        for path in PRODUCTS_T10

    },

    "elapsed_seconds":
        time.perf_counter() - START_T10

}

save_json_t10(

    record_final_t10,

    DOC_T10 /
    "SKAB_05_T10_record.json"

)

# Atualiza o registro operacional somente após
# a conclusão da auditoria e do registro final.
# Este alias mutável não integra os hashes.

REGISTER_T10.to_csv(

    DOC_T10 /
    "SKAB_05_task_register.csv",

    index=False

)

# =============================================================================
# 26. PRODUTOS CIENTÍFICOS
# =============================================================================

section_t10("PRODUTOS CIENTÍFICOS DO ENCERRAMENTO")

for path in PRODUCTS_T10:

    print(

        "[OK]",

        path.relative_to(ROOT_T10)

    )

# =============================================================================
# 27. RESUMO DEFINITIVO
# =============================================================================

summary_t10 = pd.DataFrame([

    ["Sessão", "21/21 — SKAB_05"],

    ["Tarefa", "10 — Encerramento científico"],

    ["Processamento", "CPU"],

    ["Protocolo", "SKAB_V1"],

    ["Cenário", "B"],

    ["Sessões SKAB recuperadas", 5],

    ["Tarefas anteriores auditadas", 9],

    ["Verificações anteriores",
        PREVIOUS_CHECKS_T10],

    ["Verificações T10",
        f"{N_CHECKS_T10}/{N_CHECKS_T10}"],

    ["Verificações acumuladas",

        f"{TOTAL_CHECKS_T10}/"
        f"{TOTAL_CHECKS_T10}"],

    ["Produtos anteriores distintos",
        N_PREVIOUS_PRODUCTS_T10],

    ["Produtos T10",
        len(PRODUCTS_T10)],

    ["Produtos distintos acumulados",

        record_final_t10[
            "total_distinct_session_products"
        ]],

    ["Configurações definitivas", 17],

    ["Predições definitivas", 134895],

    ["Experimentos de teste", 7],

    ["Observações de teste", 7935],

    ["Pontos de mudança", 27],

    ["Episódios anômalos", 7],

    ["Reamostragens bootstrap", 5000],

    ["Avaliações bootstrap", 85000],

    ["Comparações externas contextuais", 340],

    ["Contribuições científicas documentadas",
        len(FINDINGS_T10)],

    ["Limitações metodológicas documentadas",
        len(LIMITATIONS_T10)],

    ["Arquivos indexados para o artigo",
        len(ARTICLE_INDEX_T10)],

    ["Figuras científicas", 4],

    ["Arquivos PNG/SVG", 8],

    ["Candidato principal",
        "C01 — Random Forest"],

    ["F1 do candidato principal",
        float(rf_t10["F1"])],

    ["Maior F1 observado",
        float(cnn_t10["F1"])],

    ["Configuração de maior F1",
        "C14 — CNN1D otimizada"],

    ["Melhor ensemble",
        "C09 — ENS04"],

    ["F1 ENS04",
        float(ens_t10["F1"])],

    ["Melhor qualidade probabilística",
        "C07 — LSTM ponderada"],

    ["Novos treinamentos", 0],

    ["Novas inferências", 0],

    ["Reotimização pelo teste", "Não"],

    ["Candidato principal preservado", "Sim"],

    ["Publicação GitHub", "Pendente"],

    ["Comparação conjunta C1-C2", "Pendente"],

    ["Tarefas concluídas", "10/10"],

    ["Sessões concluídas", "21/21"],

    ["Progresso SKAB_05", "100%"],

    ["Progresso computacional geral", "100%"],

    ["Tempo de execução (min)",

        round(
            (time.perf_counter() - START_T10)
            / 60,
            3
        )],

    ["Status", "Concluída"]

], columns=["Indicador", "Resultado"])

section_t10("RESUMO DEFINITIVO — SKAB_05 T10")

display(summary_t10)

section_t10("ENCERRAMENTO CIENTÍFICO DEFINITIVO")

print("SKAB_05: 10/10 tarefas concluídas.")
print("Trabalho computacional: 21/21 sessões.")
print("Progresso computacional: 100%.")
print("Configurações avaliadas: 17/17.")
print("Predições preservadas: 134.895.")

print(
    "Verificações acumuladas:",
    f"{TOTAL_CHECKS_T10}/{TOTAL_CHECKS_T10}"
)

print("Candidato principal preservado: C01.")
print("Nenhum modelo reajustado.")
print("Nenhuma reotimização pelo teste.")

print("\nAssinatura definitiva:")
print(CLOSURE_SIGNATURE_T10)

print("\nRelatório científico final:")
print(
    DOC_T10 / "SKAB_05_final_report.md"
)

print("\nPRÓXIMOS PASSOS:")
print("1. Salvar notebook definitivo.")
print("2. Publicar SKAB_05 no GitHub.")
print("3. Consolidar resultados no artigo.")
print("4. Integrar a comparação C1-C2.")

print("\n" + "=" * 78)
print("TRABALHO COMPUTACIONAL INDIVIDUAL C1 CONCLUÍDO")
print("=" * 78)