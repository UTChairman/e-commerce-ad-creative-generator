# E-Commerce Ad Creative Generator with MLOps Pipeline

## Project Overview
This project automatically generates marketing creatives for e-commerce products using a T5 language model, with a complete MLOps pipeline including containerization, cloud deployment, data orchestration, and real-time monitoring with Slack alerts.

## Author
**UTChairman** - MLOPS Fall 2025

---

## 🚀 Live Deployment

**Status:** ✅ **PRODUCTION - LIVE ON CLOUD**

### Live Services

| Service | URL | Credentials | Description |
|---------|-----|-------------|-------------|
| **API Service** | http://159.89.216.143 | N/A | Main API endpoint |
| **API Documentation** | http://159.89.216.143/docs | N/A | Interactive Swagger UI |
| **Grafana Dashboards** | http://159.89.218.29 | admin / admin123 | Real-time monitoring with Slack alerts |
| **Prometheus Metrics** | http://45.55.101.2 | N/A | Metrics collection |
| **Raw Metrics Endpoint** | http://159.89.216.143/metrics | N/A | Prometheus format |

### Deployment Details
- **Platform:** DigitalOcean Kubernetes (DOKS)
- **Region:** NYC3 (New York)
- **Cluster:** ad-generator-cluster
- **Nodes:** 2 x Basic (2GB RAM / 1 vCPU each)
- **API Replicas:** 2 pods with auto-scaling
- **Docker Image:** umartanvir/ad-generator-api:v3
- **Monthly Cost:** $24 (covered by $200 credit = 8+ months free)

---

## 🏗️ Architecture
```
┌─────────────────────────────────────────────────────────────────┐
│                        DigitalOcean Cloud                        │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │              Kubernetes Cluster (NYC3)                      │ │
│  │                                                              │ │
│  │  ┌──────────────┐      ┌──────────────┐                    │ │
│  │  │ Ad Generator │      │ Ad Generator │                    │ │
│  │  │   API Pod 1  │      │   API Pod 2  │   (Auto-scaling)  │ │
│  │  │   (T5 Model) │      │   (T5 Model) │                    │ │
│  │  └──────┬───────┘      └──────┬───────┘                    │ │
│  │         └────────┬─────────────┘                            │ │
│  │                  │                                           │ │
│  │         ┌────────▼─────────┐                                │ │
│  │         │   LoadBalancer   │                                │ │
│  │         │  159.89.216.143  │                                │ │
│  │         └────────┬─────────┘                                │ │
│  │                  │                                           │ │
│  │         ┌────────▼─────────┐                                │ │
│  │         │   /metrics       │                                │ │
│  │         └────────┬─────────┘                                │ │
│  │                  │                                           │ │
│  │         ┌────────▼─────────┐                                │ │
│  │         │   Prometheus     │                                │ │
│  │         │   45.55.101.2    │                                │ │
│  │         └────────┬─────────┘                                │ │
│  │                  │                                           │ │
│  │         ┌────────▼─────────┐                                │ │
│  │         │    Grafana       │    ┌──────────────┐            │ │
│  │         │  159.89.218.29   │───▶│ Slack Alerts │            │ │
│  │         └──────────────────┘    └──────────────┘            │ │
│  └──────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                      Local Development                           │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              Docker Compose (Airflow)                     │   │
│  │  ┌─────────────┐  ┌──────────────┐  ┌─────────────┐     │   │
│  │  │  Webserver  │  │   Scheduler  │  │   Worker    │     │   │
│  │  └─────────────┘  └──────────────┘  └─────────────┘     │   │
│  │  ┌─────────────┐  ┌──────────────┐                       │   │
│  │  │  Postgres   │  │    Redis     │                       │   │
│  │  └─────────────┘  └──────────────┘                       │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure
```
e-commerce-ad-creative-generator-UTChairman/
├── .github/
│   └── workflows/
│       └── ci-cd.yaml              # GitHub Actions CI/CD pipeline
├── airflow/
│   ├── dags/                       # Airflow DAG definitions (copied to /dags)
│   ├── logs/                       # Airflow execution logs
│   └── webserver_config.py         # Airflow web configuration
├── dags/                           # Active Airflow DAGs
│   ├── data_ingestion_dag.py      # Daily data validation pipeline
│   └── model_training_dag.py      # Weekly model training pipeline
├── data/
│   ├── products.csv               # Original product dataset (15 products)
│   ├── products_processed.csv    # Cleaned and preprocessed data
│   ├── training_data.csv          # ML training examples
│   ├── training_metadata.txt     # Training run metadata
│   └── stats.txt                  # Dataset statistics
├── kubernetes/
│   ├── deployment.yaml            # API deployment (2 replicas)
│   ├── service.yaml               # LoadBalancer service
│   ├── hpa.yaml                   # Horizontal Pod Autoscaler
│   ├── grafana-deployment.yaml    # Grafana monitoring
│   └── prometheus-deployment.yaml # Prometheus metrics server
├── monitoring/
│   ├── grafana/
│   │   ├── dashboards.yaml        # Dashboard provisioning
│   │   ├── datasources.yaml       # Prometheus datasource config
│   │   └── ad-generator-dashboard.json  # Custom dashboard definition
│   └── prometheus/
│       └── prometheus-config.yaml # Scrape configuration
├── mlruns/                        # MLflow experiment tracking
├── models/                        # T5 model files
│   └── t5-ad-generator/
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py                # FastAPI application with metrics
│   ├── data_pipeline/
│   │   └── __init__.py
│   └── model/
│       ├── __init__.py
│       ├── train.py               # Model download/setup script
│       ├── inference.py           # Ad generation logic
│       └── log_metadata_only.py   # MLflow logging script
├── .dockerignore                  # Docker build exclusions
├── .env                           # Environment variables for Airflow
├── .gitignore                     # Git exclusions
├── docker-compose.yaml            # Airflow local development setup
├── Dockerfile                     # Multi-stage container build
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

---

## 🛠️ Technologies Used

### Machine Learning & AI
- **Transformers (Hugging Face)** - T5-small model
- **PyTorch** - Deep learning framework
- **SentencePiece** - Tokenization

### API & Web Services
- **FastAPI** - Modern API framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

### Data Processing
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - ML utilities

### Orchestration & Workflow
- **Apache Airflow** - Pipeline orchestration
- **Docker Compose** - Local multi-container setup

### Containerization & Deployment
- **Docker** - Containerization
- **Kubernetes** - Container orchestration
- **DigitalOcean DOKS** - Managed Kubernetes

### Monitoring & Observability
- **Prometheus** - Metrics collection and storage
- **Grafana** - Metrics visualization with alerting
- **Slack** - Alert notifications
- **prometheus-client** - Python metrics library

### CI/CD & Version Control
- **GitHub Actions** - CI/CD pipeline (ready)
- **Git** - Version control

### Experiment Tracking
- **MLflow** - Model versioning and tracking

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- Docker Desktop
- kubectl (Kubernetes CLI)
- Git
- DigitalOcean account (for cloud deployment)

### Local Development Setup

#### 1. Clone the Repository
```bash
git clone https://github.com/MLOPS-Fall-2025/e-commerce-ad-creative-generator-UTChairman.git
cd e-commerce-ad-creative-generator-UTChairman
```

#### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
# On Linux/Mac: source venv/bin/activate
```

#### 3. Install Dependencies
```bash
python -m pip install --upgrade pip
pip install sentencepiece --only-binary :all:
pip install -r requirements.txt
```

#### 4. Download the Model
```bash
python src/model/train.py
```

#### 5. Run API Locally
```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Access at: http://localhost:8000/docs

---

## 📡 API Documentation

### Endpoints

| Endpoint | Method | Description | Response Time |
|----------|--------|-------------|---------------|
| `/` | GET | API info and health status | <50ms |
| `/health` | GET | Kubernetes health probe | <50ms |
| `/generate` | POST | Generate ad creative | 200-500ms |
| `/metrics` | GET | Prometheus metrics | <50ms |

### Example API Usage

#### Generate Ad Creative
```bash
curl -X POST "http://159.89.216.143/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Wireless Gaming Headset",
    "description": "Premium noise-cancelling headset with 7.1 surround sound",
    "max_length": 128
  }'
```

**Response:**
```json
{
  "product_name": "Wireless Gaming Headset",
  "generated_ad": "Wireless Gaming Headset! Premium noise-cancelling headset with 7.1 surround sound. Experience immersive audio quality. Get yours today!",
  "generation_time": 0.347
}
```

#### Health Check
```bash
curl http://159.89.216.143/health
```

**Response:**
```json
{
  "status": "healthy"
}
```

#### Get Metrics
```bash
curl http://159.89.216.143/metrics
```

**Response (Prometheus format):**
```
# HELP api_requests_total Total API requests
# TYPE api_requests_total counter
api_requests_total{endpoint="/",status="success"} 145.0
api_requests_total{endpoint="/generate",status="success"} 1247.0
api_requests_total{endpoint="/health",status="success"} 892.0
# HELP generation_success_total Successful generations
# TYPE generation_success_total counter
generation_success_total 1247.0
...
```

---

## 📊 Monitoring & Observability

### Live Monitoring Stack

**Prometheus (Metrics Collection):** http://45.55.101.2
- Scraping metrics every 15 seconds
- Storing time-series data
- Query interface available
- Data retention: 15 days

**Grafana (Dashboards & Alerts):** http://159.89.218.29
- **Login:** admin / admin123
- **Dashboard:** "Ad Generator API Metrics"
- **Real-time visualization of:**
  - Total API requests (counter)
  - Request rate per minute (graph)
  - Successful vs failed generations (stats)
  - API latency 95th percentile (graph)
- **Auto-refresh:** Every 5 seconds
- **Alerts configured:**
  - ⚠️ High API Failure Rate (> 0.5 failures/min)
  - ⚠️ High API Latency (95th percentile > 2s)
- **Alert channel:** Slack notifications to team workspace

**API Metrics Endpoint:** http://159.89.216.143/metrics
- Prometheus-format metrics
- **Available metrics:**
  - `api_requests_total` - Total requests by endpoint and status
  - `api_request_latency_seconds` - Request latency histogram
  - `generation_success_total` - Successful ad generations
  - `generation_failure_total` - Failed ad generations

### Monitoring Architecture
```
API (Port 8000) 
    ↓ Exposes /metrics
Prometheus (Port 9090) 
    ↓ Scrapes & stores metrics every 15s
Grafana (Port 3000) 
    ↓ Visualizes metrics & triggers alerts
Slack Webhook
    ↓ Receives alert notifications
Team Workspace
```

### Key Metrics Tracked
- **Request Volume:** Total API calls over time
- **Success Rate:** Percentage of successful generations
- **Latency:** p50, p95, p99 response times
- **Error Rate:** Failed requests by endpoint
- **Throughput:** Requests per minute

### Alert Rules
1. **High Failure Rate Alert:**
   - Trigger: > 0.5 failures per minute
   - Action: Immediate Slack notification
   - Severity: Warning
   
2. **High Latency Alert:**
   - Trigger: 95th percentile > 2 seconds
   - Action: Immediate Slack notification
   - Severity: Warning

---

## 🧪 MLflow Experiment Tracking

**MLflow Tracking (Local):**
- Tracking URI: `file:./mlruns`
- Experiments stored locally in ./mlruns directory
- Run `mlflow ui --host 0.0.0.0 --port 5000` to view

**Logged Information:**
- **Model parameters:** vocab_size, d_model, num_layers
- **Model metrics:** size (230.83 MB), parameter count (60.5M)
- **Training artifacts:** model files, config, tokenizer
- **Tags:** stage=production, deployment=kubernetes, author=UTChairman

**Example experiment run:**
- **Experiment:** ad-generator-training
- **Run ID:** 55e47517c8fd4e2ca3a0a33e5bfeb1ab
- **Model:** T5-small (242M parameters)
- **Artifacts:** Complete model directory with weights and config

**View experiments locally:**
```bash
mlflow ui --host 0.0.0.0 --port 5000
# Access at http://localhost:5000
```

---

## 🔄 Data Pipeline (Apache Airflow)

### Running Airflow Locally
```bash
# Start Airflow with Docker Compose
docker compose up -d

# Access Airflow UI
# URL: http://localhost:8080
# Username: airflow
# Password: airflow

# Stop Airflow
docker compose down
```

### DAG 1: Data Ingestion Pipeline

**Schedule:** Daily at midnight  
**Tags:** `data`, `etl`, `preprocessing`

**Tasks:**
1. **validate_data** - Quality checks on product data
   - Validates 15 required fields
   - Checks for missing values
   - Verifies data types
   - Detects duplicates

2. **preprocess_data** - Data cleaning and feature engineering
   - Strips whitespace
   - Removes duplicates
   - Creates text length features
   - Generates word count metrics

3. **generate_statistics** - Dataset analysis
   - Calculates category distribution
   - Computes description statistics
   - Generates summary report

**Outputs:**
- `data/products_processed.csv` - Cleaned dataset
- `data/stats.txt` - Statistical summary

### DAG 2: Model Training Pipeline

**Schedule:** Weekly (Sundays at midnight)  
**Tags:** `model`, `training`, `mlops`

**Tasks:**
1. **check_data_freshness** - Validates data age
   - Checks last modification time
   - Warns if data > 7 days old

2. **prepare_training_data** - Creates ML training examples
   - Formats input/target pairs
   - Categorizes by product type
   - Saves to training CSV

3. **log_training_metadata** - Tracks training runs
   - Records timestamps
   - Logs data sources
   - Documents model version

**Outputs:**
- `data/training_data.csv` - ML-ready dataset
- `data/training_metadata.txt` - Training metadata

---

## 🐳 Docker

### Docker Hub
**Repository:** https://hub.docker.com/r/umartanvir/ad-generator-api

### Available Images
- `umartanvir/ad-generator-api:latest` - Latest stable version
- `umartanvir/ad-generator-api:v3` - Production version (T5 with legacy tokenizer)
- `umartanvir/ad-generator-api:v2` - Previous version

### Local Docker Commands
```bash
# Pull the image
docker pull umartanvir/ad-generator-api:v3

# Run locally
docker run -p 8000:8000 umartanvir/ad-generator-api:v3

# Build new version
docker build -t umartanvir/ad-generator-api:v4 .

# Push to Docker Hub
docker push umartanvir/ad-generator-api:v4
```

### Multi-Stage Dockerfile
The Dockerfile uses multi-stage builds for optimization:
1. **Base Stage:** System dependencies (cmake, build-essential)
2. **Dependencies Stage:** Python packages
3. **Final Stage:** Application code + models

**Image Size:** ~3-4 GB (includes PyTorch CPU + T5 model)

---

## ☸️ Kubernetes Deployment

### Local Kubernetes (Docker Desktop)
```bash
# Enable Kubernetes in Docker Desktop Settings

# Deploy all services
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/hpa.yaml

# Check status
kubectl get pods
kubectl get services
kubectl get hpa

# Port forward to access locally
kubectl port-forward service/ad-generator-service 8000:80
```

### Cloud Kubernetes (DigitalOcean)
```bash
# Download kubeconfig from DigitalOcean
# https://cloud.digitalocean.com/kubernetes

# Set KUBECONFIG
export KUBECONFIG=~/.kube/config-do

# Deploy application
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/hpa.yaml

# Deploy monitoring
kubectl apply -f kubernetes/prometheus-deployment.yaml
kubectl apply -f kubernetes/grafana-deployment.yaml

# Verify deployment
kubectl get pods
kubectl get services
kubectl get hpa

# Check logs
kubectl logs -f deployment/ad-generator-api
```

### Kubernetes Resources

**Deployment:**
- **Replicas:** 2 (high availability)
- **Strategy:** RollingUpdate
- **Resources:**
  - Requests: 200m CPU, 256Mi memory
  - Limits: 500m CPU, 1Gi memory
- **Health Checks:**
  - Liveness: GET /health every 10s
  - Readiness: GET /health every 5s

**Service:**
- **Type:** LoadBalancer
- **Port:** 80 (external) → 8000 (container)
- **External IP:** Assigned by cloud provider

**HPA (Horizontal Pod Autoscaler):**
- **Min Replicas:** 2
- **Max Replicas:** 10
- **CPU Target:** 70%
- **Memory Target:** 80%

---

## 🔧 Development Workflow

### Making Changes

1. **Develop locally**
```bash
# Make code changes
# Test locally
uvicorn src.api.main:app --reload
```

2. **Build Docker image**
```bash
docker build -t umartanvir/ad-generator-api:v4 .
```

3. **Test container locally**
```bash
docker run -p 8000:8000 umartanvir/ad-generator-api:v4
# Test at http://localhost:8000/docs
```

4. **Push to Docker Hub**
```bash
docker push umartanvir/ad-generator-api:v4
```

5. **Update Kubernetes**
```bash
# Edit kubernetes/deployment.yaml
# Change image tag to :v4

kubectl apply -f kubernetes/deployment.yaml
kubectl rollout restart deployment/ad-generator-api
```

6. **Verify deployment**
```bash
kubectl rollout status deployment/ad-generator-api
kubectl get pods
```

---

## 🐛 Troubleshooting

### Pods stuck in Pending
```bash
kubectl describe pod <pod-name>
# Check Events section for resource issues
# Solution: Reduce CPU/memory requests in deployment.yaml
```

### Model fails to load in container
```bash
kubectl logs <pod-name>
# Check for missing dependencies
# Solution: Ensure sentencepiece is in requirements.txt
```

### Service not accessible
```bash
kubectl get services
# Wait for EXTERNAL-IP (2-3 minutes on cloud)
# Check if LoadBalancer is provisioning
```

### Grafana can't connect to Prometheus
```bash
# Verify Prometheus is running
kubectl get pods | grep prometheus

# Check Prometheus targets
# Go to http://<prometheus-ip>:9090/targets
# ad-generator-api should be "UP"

# In Grafana datasource, use:
# http://prometheus:80 (internal cluster DNS)
```

### Airflow DAGs not appearing
```bash
# Check DAG files are in /dags folder (not /airflow/dags)
# Restart Airflow
docker compose restart

# Check logs
docker compose logs -f airflow-scheduler
```

### Slack alerts not working
```bash
# In Grafana, test the contact point
# Check Slack webhook URL is correct
# Verify Slack app has proper permissions
# Check alert rules are enabled
```

---

## 💰 Cost Management

### Current Monthly Costs
- **DigitalOcean Kubernetes:** $24/month
  - 2 nodes @ $12/month each
- **LoadBalancers:** Included
- **Total:** ~$24/month

### Free Credits
- **DigitalOcean:** $200 credit
- **Duration:** 8+ months free hosting

### Cost Optimization Tips
1. **Scale down during development**
```bash
   kubectl scale deployment ad-generator-api --replicas=1
```

2. **Use smaller node sizes**
   - Current: 2GB RAM / 1 vCPU
   - Can use: 1GB RAM nodes for testing

3. **Delete cluster when not in use**
```bash
   # Destroy cluster via DigitalOcean dashboard
   # Rebuild anytime with saved manifests
```

4. **Stop Airflow when not needed**
```bash
   docker compose down
```

---

## 🎯 Project Status

### ✅ Completed Features

**Core MLOps Pipeline:**
- ✅ T5 ML Model for ad generation
- ✅ REST API with FastAPI
- ✅ Docker containerization
- ✅ Cloud Kubernetes deployment (DigitalOcean)
- ✅ Prometheus metrics collection
- ✅ Grafana live dashboards with Slack alerts
- ✅ Apache Airflow data pipelines (2 DAGs)
- ✅ MLflow experiment tracking (local)
- ✅ Health checks and monitoring
- ✅ Horizontal Pod Autoscaler
- ✅ LoadBalancer with public IP

**DevOps Best Practices:**
- ✅ Clean Git repository structure
- ✅ Comprehensive documentation
- ✅ Docker Hub image publication
- ✅ Kubernetes manifests
- ✅ Multi-stage Dockerfile
- ✅ Environment configuration
- ✅ .gitignore for large files

**Data Pipeline:**
- ✅ Data validation DAG (daily)
- ✅ Model training preparation DAG (weekly)
- ✅ Automated preprocessing
- ✅ Statistics generation

**Monitoring:**
- ✅ Real-time metrics dashboards
- ✅ Request/latency tracking
- ✅ Success/failure monitoring
- ✅ Auto-refresh dashboards (5s)
- ✅ Slack alert notifications

### 🔄 Ready But Not Deployed
- 🔄 CI/CD with GitHub Actions (requires billing setup)
- 🔄 Model fine-tuning on custom data

### 📈 Future Enhancements
- ⏳ Advanced alerting rules (PagerDuty, email)
- ⏳ A/B testing framework
- ⏳ Rate limiting
- ⏳ API authentication
- ⏳ Multi-region deployment
- ⏳ Database integration
- ⏳ Caching layer (Redis)

---

## 📚 Documentation

### Key Files
- `README.md` - This file (project documentation)
- `requirements.txt` - Python dependencies
- `Dockerfile` - Container build instructions
- `docker-compose.yaml` - Airflow local setup
- `kubernetes/*.yaml` - K8s deployment manifests

### API Documentation
- **Interactive Docs:** http://159.89.216.143/docs
- **OpenAPI Spec:** http://159.89.216.143/openapi.json

### Monitoring Dashboards
- **Grafana:** http://159.89.218.29
- **Prometheus:** http://45.55.101.2

---

## 🤝 Contributing

This is an educational project for MLOPS Fall 2025 coursework.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make changes
4. Test locally
5. Submit pull request

---

## 📄 License

This project is for educational purposes as part of MLOPS Fall 2025 coursework.

---

## 📞 Contact

- **GitHub:** [@UTChairman](https://github.com/UTChairman)
- **Repository:** [e-commerce-ad-creative-generator-UTChairman](https://github.com/MLOPS-Fall-2025/e-commerce-ad-creative-generator-UTChairman)
- **Docker Hub:** [umartanvir/ad-generator-api](https://hub.docker.com/r/umartanvir/ad-generator-api)

---

## 🏆 Project Achievements

- ✅ **Production-ready MLOps pipeline** deployed to cloud
- ✅ **Live API** serving predictions with <500ms latency
- ✅ **Real-time monitoring** with Grafana dashboards
- ✅ **Automated alerts** via Slack integration
- ✅ **Automated data pipelines** with Apache Airflow
- ✅ **High availability** with 2 replicas and auto-scaling
- ✅ **Complete observability** with Prometheus metrics
- ✅ **Experiment tracking** with MLflow
- ✅ **Professional documentation** and clean code structure

---

**Last Updated:** December 2025  
**Status:** ✅ Production Ready  
**Deployment:** 🌐 Live on DigitalOcean Cloud  
**Monitoring:** 📊 Real-time dashboards active  
**Alerting:** 🚨 Slack notifications enabled

---

## 🎓 Academic Integrity Statement

This project was developed as part of the MLOPS Fall 2025 course. All code, documentation, and deployment work is original and represents my own learning and implementation of MLOps concepts and practices.

---

**⭐ If you find this project helpful, please star the repository!**
