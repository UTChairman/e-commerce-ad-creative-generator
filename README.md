# E-Commerce Ad Creative Generator — Production-Style MLOps Platform

End-to-end reference implementation for **serving a generative ML model** (Google **T5-small** via Hugging Face) behind a **FastAPI** service, packaged for **Docker** and **Kubernetes**, with **metrics, dashboards, autoscaling, workflow orchestration**, and **CI/CD** automation. Built as a capstone-style project demonstrating how ML capabilities are delivered reliably in a cloud-native environment.

**Audience:** Hiring managers and recruiters screening for **MLOps**, **DevOps**, **Platform / SRE**, and **Cloud Engineering** roles — this README maps the repository to concrete, interview-ready competencies.

---

## At a glance

| Dimension | What is demonstrated |
|-----------|----------------------|
| **Machine learning** | Text generation with **T5** (conditional generation), tokenizer lifecycle, CPU/GPU-aware inference, beam search decoding |
| **MLOps** | Model artifact layout, optional **MLflow** tracking, **Airflow** DAGs for data validation and training-data preparation, reproducible container images |
| **DevOps** | **Docker** multi-stage-style dependency layering, **GitHub Actions** (lint, test smoke, build/push), **kubectl** rollout patterns |
| **Cloud** | **Kubernetes** workloads on **DigitalOcean Kubernetes (DOKS)**-compatible manifests: Deployment, LoadBalancer Service, **HPA** |
| **Observability** | **Prometheus** scrape config, **`prometheus_client`** instrumentation in Python, **Grafana** dashboard provisioning |

---

## Competency map (for recruiters)

This project shows you can work across the **ML product boundary**: not only training or-only deployment, but **how inference is shipped, observed, and operated**.

### MLOps

- **Model serving:** Load model at API startup; fail-fast health semantics when the model is unavailable (`503` on `/health` and `/generate` when `generator is None`).
- **Inference engineering:** Structured prompt template alignment between Airflow-prepared training pairs and runtime (`generate ad for: {product} - {description}`).
- **Data pipelines:** Scheduled DAGs for validation, preprocessing, statistics, training-example materialization, and metadata logging.
- **Experimentation hooks:** `mlflow` in dependencies; local tracking convention (`mlruns/`, gitignored) as described in project docs.
- **Honest scope:** The training DAG **prepares** supervised pairs and metadata; the bundled `train.py` **materializes pretrained `t5-small`** for local serving. A full fine-tune loop can plug into the same artifact and CI patterns — the repo emphasizes **operational wiring** first.

### DevOps

- **Containerization:** Application image with pinned ML stack; separation of fast vs heavy dependency installs in `Dockerfile`.
- **CI/CD:** GitHub Actions workflow: **flake8**, import smoke test, **Docker Buildx**, registry push, **DigitalOcean `doctl`**, `kubectl apply`, rollout restart, status verification.
- **Configuration as code:** Kubernetes YAML, Prometheus ConfigMap, Grafana provisioning files version-controlled.
- **Quality gates:** Lint stage fails on selected error classes; complexity/line-length reported as warnings.

### Cloud & platform engineering

- **Kubernetes primitives:** Deployment (replicas, probes, resource requests/limits), ClusterIP/LoadBalancer exposure pattern, autoscaling policy.
- **Health & readiness:** HTTP probes against `/health` aligned with how orchestrators route traffic.
- **Observability stack:** Metrics exposition on `/metrics`, central scrape, dashboard JSON as code.
- **Cost / scale awareness:** HPA min/max replicas, CPU and memory utilization targets — shows understanding of **horizontal scale** vs vertical limits.

---

## Architecture

### High-level data and control flow

```mermaid
flowchart TB
  subgraph dev["Developer workflow"]
    GH[GitHub Actions]
    DH[Docker Hub]
    GH --> DH
  end

  subgraph k8s["Kubernetes cluster"]
    LB[LoadBalancer Service]
    API1[API Pod]
    API2[API Pod]
    HPA[HPA]
    LB --> API1
    LB --> API2
    HPA --> API1
    HPA --> API2
    PROM[Prometheus]
    GRAF[Grafana]
    PROM --> GRAF
    PROM -->|scrape /metrics| LB
  end

  subgraph local["Local / scheduled pipelines"]
    AF[Airflow scheduler / workers]
    PG[(PostgreSQL)]
    RD[(Redis)]
    AF --> PG
    AF --> RD
    AF -->|read/write data| DATA[(data/ volumes)]
  end

  DH -->|pull image| API1
  GH -->|kubectl apply| k8s
```

### Request path (inference)

1. Client hits **LoadBalancer** → **Service** (`port 80` → `targetPort 8000`).
2. **FastAPI** (`src/api/main.py`) validates JSON with **Pydantic**.
3. **`AdCreativeGenerator`** (`src/model/inference.py`) tokenizes input, runs **T5** generation (beam search), decodes text.
4. **Prometheus** metrics updated: request counts, latency histogram, generation success/failure counters.

### ML lifecycle (as implemented in this repo)

| Stage | Implementation |
|-------|----------------|
| **Data** | `data/products.csv` sample catalog; Airflow DAGs validate and preprocess |
| **Training prep** | `model_training_pipeline` DAG builds input/target pairs → `training_data.csv` |
| **Model binary** | `src/model/train.py` downloads **Hugging Face `t5-small`** → `./models/t5-ad-generator` (gitignored; required for local/container run) |
| **Serving** | FastAPI + Uvicorn; model loaded on startup |
| **Monitoring** | `prometheus_client` + Grafana dashboards |

---

## Technology stack

### Application & ML

| Component | Technology | Version (see `requirements.txt`) |
|-----------|------------|----------------------------------|
| API framework | **FastAPI** | 0.104.1 |
| ASGI server | **Uvicorn** | 0.24.0 |
| Validation | **Pydantic** | 2.5.0 |
| Model | **T5** (`T5ForConditionalGeneration`) | via **Transformers** 4.35.2 |
| Runtime | **PyTorch** | 2.5.1 |
| Tokenization | **SentencePiece** (T5 tokenizer) | 0.2.1 in requirements |
| Data | **Pandas**, **scikit-learn** | 2.1.3 / 1.3.2 |
| Utilities | **requests**, **python-dotenv** | — |

### Operations & orchestration

| Concern | Technology |
|---------|------------|
| Containers | **Docker** (`Dockerfile`, `.dockerignore`) |
| Local orchestration | **Docker Compose** (Airflow official stack: **Postgres**, **Redis**, **CeleryExecutor**) |
| Workflow scheduling | **Apache Airflow** 2.10.4 |
| Container orchestration | **Kubernetes** (Deployment, Service, HPA, monitoring Deployments) |
| CI/CD | **GitHub Actions** (`.github/workflows/ci-cd.yaml`) |
| Cloud CLI | **DigitalOcean `doctl`** (deploy job) |
| Metrics | **Prometheus** + **prometheus-client** |
| Dashboards | **Grafana** (provisioning YAML + dashboard JSON) |
| Experiment tracking | **MLflow** (dependency + local URI convention) |

---

## Repository layout (actual tree)

```
e-commerce-ad-creative-generator-UTChairman/
├── .github/workflows/ci-cd.yaml    # Lint, smoke test, build/push, deploy
├── airflow/                        # Airflow config + duplicate DAG copies
│   ├── dags/
│   └── webserver_config.py
├── dags/                           # DAGs mounted into Airflow in Compose
│   ├── data_ingestion_dag.py       # Validation, preprocess, stats
│   └── model_training_dag.py       # Freshness check, training CSV, metadata
├── data/
│   ├── products.csv                # Committed sample data
│   ├── stats.txt / training_metadata.txt  # Pipeline outputs (when run)
├── kubernetes/
│   ├── deployment.yaml             # API Deployment + probes + resources
│   ├── service.yaml                # LoadBalancer
│   ├── hpa.yaml                    # CPU 70%, memory 80%, 2–10 replicas
│   ├── prometheus-deployment.yaml
│   └── grafana-deployment.yaml
├── monitoring/
│   ├── prometheus/prometheus-config.yaml   # Scrapes ad-generator-service:80/metrics
│   └── grafana/                    # datasources, dashboards, JSON dashboard
├── src/
│   ├── api/main.py                 # FastAPI app + Prometheus
│   └── model/
│       ├── inference.py            # T5 load + generate
│       └── train.py                # Download & save t5-small locally
├── Dockerfile
├── docker-compose.yaml             # Airflow local stack
├── requirements.txt
└── README.md
```

**Note:** `models/` and most generated `*.csv` files are **gitignored**; clone the repo and run `python src/model/train.py` (or supply your own model directory) before starting the API.

---

## API reference

Base URL: local `http://localhost:8000` when running Uvicorn; cloud URL depends on your LoadBalancer.

| Method | Path | Purpose |
|--------|------|---------|
| `GET` | `/` | Service info + `model_loaded` flag |
| `GET` | `/health` | Liveness/readiness; **503** if model failed to load |
| `POST` | `/generate` | JSON body: `product_name`, `description`, optional `max_length` (default 128) |
| `GET` | `/metrics` | Prometheus text exposition |

**Example**

```bash
curl -s -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"product_name":"Wireless Gaming Headset","description":"ANC, 7.1 surround","max_length":128}'
```

**Instrumented metrics (non-exhaustive)**

- `api_requests_total{endpoint,status}` — Counter
- `api_request_latency_seconds` — Histogram (generation path)
- `generation_success_total` / `generation_failure_total` — Counters

---

## Kubernetes & scaling (what the manifests encode)

- **Deployment** (`kubernetes/deployment.yaml`): container image for the API, env e.g. `MODEL_PATH`, **liveness** and **readiness** HTTP probes on `/health`, CPU/memory **requests** and **limits**.
- **Service** (`kubernetes/service.yaml`): `type: LoadBalancer`, port **80** → application **8000**.
- **HPA** (`kubernetes/hpa.yaml`): **minReplicas 2**, **maxReplicas 10**, targets **70% CPU** and **80% memory** utilization.

This pattern is portable to other managed Kubernetes offerings (EKS, GKE, AKS) with minimal edits to cloud-specific annotations or ingress.

---

## Observability

- **Application:** `prometheus_client` registers metrics in-process; `/metrics` follows Prometheus exposition format.
- **Prometheus:** `monitoring/prometheus/prometheus-config.yaml` defines scrape interval (e.g. **15s**) and static target **`ad-generator-service:80`** with `metrics_path: '/metrics'`.
- **Grafana:** Datasource and dashboard provisioning under `monitoring/grafana/` (dashboard JSON as code).

**Operational takeaway:** You can explain **RED**-style signals (rate, errors, duration) from counters and histograms, and how dashboards/alerts close the loop for on-call or SRE-style ownership.

---

## CI/CD pipeline (GitHub Actions)

File: `.github/workflows/ci-cd.yaml`

1. **On `push` / `pull_request` to `main`**
   - Checkout, Python **3.12**, `pip install` requirements.
   - **flake8**: strict fail on syntax/undefined-name classes; additional rules as warnings.
   - **Smoke test:** `import fastapi`, `import transformers`.

2. **On `push` to `main` only** (after tests)
   - **Docker Buildx** build and push to Docker Hub (`DOCKER_USERNAME` / `DOCKER_PASSWORD` secrets).
   - Tags: date-time tag + `latest`; optional registry cache for faster builds.

3. **Deploy job**
   - Install **`doctl`** with `DIGITALOCEAN_ACCESS_TOKEN`.
   - Save kubeconfig for cluster **`ad-generator-cluster`**.
   - `kubectl apply` for `deployment.yaml`, `service.yaml`, `hpa.yaml`.
   - **`kubectl rollout restart`** and **`kubectl rollout status`** for verification.

**Interview angle:** Articulate trade-offs — e.g. why restart after apply, how to migrate to GitOps (Argo CD / Flux), and how secrets should be externalized (Kubernetes Secrets, sealed secrets, or cloud secret managers) instead of baking into images.

---

## Local development

### Prerequisites

- **Python 3.12+**
- **Docker Desktop** (for Airflow Compose and optional local K8s)
- **kubectl** (optional, for manifest validation or remote clusters)

### Python environment and model artifacts

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -U pip
pip install sentencepiece --only-binary :all:   # avoids build issues on some platforms
pip install -r requirements.txt
python src/model/train.py
```

### Run the API

```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Open **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)

### Run Airflow (Docker Compose)

```bash
docker compose up -d
```

Use the Airflow UI (default port **8080** per Compose file) to enable and trigger DAGs. DAG files live under `dags/` and data under `data/` as mounted volumes.

---

## Airflow DAGs (operational semantics)

### `data_ingestion_pipeline` (`dags/data_ingestion_dag.py`)

- Validates **`products.csv`**: required columns, nulls, duplicates, non-empty text fields.
- Preprocesses: strip whitespace, dedupe by `product_id`, feature-style columns (e.g. text length).
- Writes processed outputs and statistics under the Airflow-mounted data path.

### `model_training_pipeline` (`dags/model_training_dag.py`)

- Checks freshness of **`products_processed.csv`** (warns if older than 7 days).
- Builds supervised **input/target** rows consistent with the runtime prompt pattern.
- Emits **`training_data.csv`** and **`training_metadata.txt`**.

---

## Docker image

- **Base:** `python:3.12-slim` with compiler toolchain for native dependencies.
- **PyTorch:** CPU wheel from PyTorch index in `Dockerfile` (suitable for typical cluster nodes without GPUs).
- **Runtime command:** `uvicorn src.api.main:app --host 0.0.0.0 --port 8000`

**Note:** Align **SentencePiece** versions between local `requirements.txt` and `Dockerfile` if you hit tokenizer/runtime mismatches in CI vs laptop.

---

## Security & production hardening (recommended next steps)

This repository prioritizes **teaching and demonstration**. For real production workloads, reviewers often expect discussion of:

- **Secrets:** Registry credentials, kube tokens, and Grafana admin passwords via **Secrets** / vault integration — not committed to git.
- **TLS:** Terminate HTTPS at ingress or cloud load balancer.
- **AuthN/Z on APIs:** API keys, OAuth2, or mTLS for `/generate`.
- **Rate limiting & quotas:** Protect inference endpoints from abuse.
- **SBOM & image scanning:** Trivy, Grype, or registry-native scanning in CI.
- **NetworkPolicy:** Restrict pod-to-pod traffic in cluster.

Mentioning these in interviews alongside what is already implemented signals **mature production thinking**.

---

## Suggested talking points (interviews)

1. **Why Prometheus in the app process?** Low-latency, pull-based metrics; standard histograms for SLO-style latency analysis.
2. **Why HPA on CPU and memory?** Simple signals for stateless inference; custom metrics (e.g. queue depth) could refine scaling.
3. **Why Airflow for batch and K8s for serving?** Separation of **throughput-oriented batch** vs **latency-sensitive online** paths — common enterprise pattern.
4. **What would fine-tuning change?** Add a training job (GPU node pool or managed training), write artifacts to object storage, promote versions via CI and staged Deployments (canary / blue-green).

---

## Troubleshooting (short)

| Symptom | Likely cause | Direction |
|---------|--------------|-----------|
| `503` on `/health` | `models/t5-ad-generator` missing or load error | Run `train.py`, check logs at startup |
| Pods **Pending** | Insufficient cluster resources | Lower requests in `deployment.yaml` or resize nodes |
| Grafana no data | Prometheus target down or wrong Service DNS | Verify `kubectl get svc`, Prometheus **Targets** UI |
| DAGs missing in UI | Wrong volume path for DAG folder | Confirm Compose mounts and `dags/` path |

---

## Author & context

- **Author:** UTChairman  
- **Context:** MLOps coursework / portfolio project (Fall 2025)  
- **Intent:** Demonstrate **end-to-end** skills from **model serving** through **cloud deployment**, **observability**, and **automation**.

---

## License

Educational / portfolio use. See course or repository policy for redistribution.

---

## Acknowledgments

- **Hugging Face Transformers** and **PyTorch** communities  
- **Apache Airflow** Docker Compose reference stack  
- **Prometheus** and **Grafana** ecosystems  

If this project aligns with roles you are hiring for — **MLOps Engineer**, **ML Platform**, **DevOps**, **Cloud Engineer**, **SRE** — the sections **Competency map**, **Architecture**, and **CI/CD** are intended to map directly to job descriptions and technical screens.
