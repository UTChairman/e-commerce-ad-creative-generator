# E-Commerce Ad Creative Generator with MLOps Pipeline

## Project Overview
This project automatically generates marketing creatives for e-commerce products using a T5 language model, with a complete MLOps pipeline including containerization, cloud deployment, and monitoring.

## Author
**UTChairman** - MLOPS Fall 2025

## 🚀 Live Deployment

**Status:** ✅ **LIVE on DigitalOcean Kubernetes**

**API Endpoint:** http://159.89.216.143

**API Documentation:** http://159.89.216.143/docs

**Deployment Details:**
- **Platform:** DigitalOcean Kubernetes (DOKS)
- **Cluster:** ad-generator-cluster (NYC3 region)
- **Nodes:** 2 x Basic (2GB RAM / 1 vCPU)
- **Replicas:** 2 pods with auto-scaling capability
- **Docker Image:** umartanvir/ad-generator-api:v3

**Test the Live API:**
```bash
# Health check
curl http://159.89.216.143/health

# Generate ad creative
curl -X POST "http://159.89.216.143/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Wireless Gaming Mouse",
    "description": "High-precision RGB gaming mouse with 16000 DPI sensor",
    "max_length": 128
  }'
```

## Architecture Components
- **Data Pipeline**: Airflow orchestrates data ingestion and processing
- **Model**: T5-small model for generating ad creatives
- **API**: FastAPI service for inference
- **Deployment**: Docker containers on Cloud Kubernetes (DigitalOcean)
- **Monitoring**: Prometheus metrics integration
- **CI/CD**: GitHub Actions ready
- **Experiment Tracking**: MLflow for model management

## Project Structure
```
e-commerce-ad-creative-generator-UTChairman/
├── .github/
│   └── workflows/          # CI/CD pipeline configurations
├── airflow/
│   └── dags/              # Airflow DAG definitions
├── data/
│   └── products.csv       # Product dataset (15 products)
├── kubernetes/            # K8s deployment manifests
│   ├── deployment.yaml    # Kubernetes deployment config
│   ├── service.yaml       # LoadBalancer service
│   └── hpa.yaml          # Horizontal Pod Autoscaler
├── monitoring/
│   ├── prometheus/        # Prometheus configs
│   └── grafana/          # Grafana configs
├── src/
│   ├── api/              # FastAPI inference service
│   │   └── main.py       # API with Prometheus metrics
│   ├── data_pipeline/    # Data processing scripts
│   └── model/            # Model training and inference
│       ├── train.py      # Model download/setup
│       └── inference.py  # Ad generation logic
├── requirements.txt       # Python dependencies
├── Dockerfile            # Multi-stage container build
├── .dockerignore         # Docker build exclusions
├── .gitignore           # Git exclusions
└── README.md
```

## Technologies Used
- **ML/AI:** Transformers (Hugging Face T5), PyTorch
- **API:** FastAPI, Uvicorn
- **Containerization:** Docker
- **Orchestration:** Kubernetes (DigitalOcean)
- **Monitoring:** Prometheus metrics
- **Experiment Tracking:** MLflow
- **Data Orchestration:** Apache Airflow
- **CI/CD:** GitHub Actions
- **Version Control:** Git, GitHub

## Setup Instructions

### Prerequisites
- Python 3.12+
- Docker Desktop
- Git 2.51.0+
- kubectl (Kubernetes CLI)
- DigitalOcean account (for cloud deployment)

### Local Development Setup

1. **Clone the repository:**
```bash
git clone https://github.com/MLOPS-Fall-2025/e-commerce-ad-creative-generator-UTChairman.git
cd e-commerce-ad-creative-generator-UTChairman
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows Git Bash
# On Linux/Mac: source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install sentencepiece  # Required for T5 tokenizer
```

4. **Download the model:**
```bash
python src/model/train.py
```

5. **Run the API locally:**
```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Access at: http://localhost:8000/docs

## API Endpoints
- `GET /` - API info and status
- `GET /health` - Kubernetes health probe (returns 503 if model not loaded)
- `POST /generate` - Generate ad creative for a product
- `GET /metrics` - Prometheus metrics endpoint

### Example API Request
```bash
curl -X POST "http://159.89.216.143/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Premium Wireless Headphones",
    "description": "Noise-cancelling headphones with 30-hour battery life",
    "max_length": 128
  }'
```

**Response:**
```json
{
  "product_name": "Premium Wireless Headphones",
  "generated_ad": "Premium Wireless Headphones! Noise-cancelling headphones with 30-hour battery life...",
  "generation_time": 0.45
}
```

## Docker Hub
**Image Repository:** https://hub.docker.com/r/umartanvir/ad-generator-api
```bash
# Pull the image
docker pull umartanvir/ad-generator-api:v3

# Run locally
docker run -p 8000:8000 umartanvir/ad-generator-api:v3
```

## Kubernetes Deployment

### Local Kubernetes (Docker Desktop)
```bash
# Enable Kubernetes in Docker Desktop Settings

# Deploy
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/hpa.yaml

# Check status
kubectl get pods
kubectl get services
```

### Cloud Kubernetes (DigitalOcean)
```bash
# Download kubeconfig from DigitalOcean
# Set KUBECONFIG environment variable
export KUBECONFIG=~/.kube/config-do

# Deploy
kubectl apply -f kubernetes/

# Verify deployment
kubectl get pods
kubectl get services
kubectl get hpa
```

## 📊 Monitoring

**Prometheus Metrics:** http://159.89.216.143/metrics

**Available Metrics:**
- `api_requests_total` - Total API requests by endpoint and status
- `api_request_latency_seconds` - Request latency histogram
- `generation_success_total` - Successful ad generations
- `generation_failure_total` - Failed ad generations

## 🎯 Project Status

### ✅ Completed
- ✅ Project structure and repository setup
- ✅ Data preparation (15 product samples)
- ✅ ML Model (T5-small) download and inference
- ✅ FastAPI REST API with Prometheus metrics
- ✅ Docker containerization (multi-stage build)
- ✅ Kubernetes manifests (deployment, service, HPA)
- ✅ **Cloud deployment on DigitalOcean Kubernetes**
- ✅ Health checks and monitoring endpoints
- ✅ Clean Git repository with .gitignore
- ✅ Docker Hub image publication
- ✅ High availability (2 replicas)
- ✅ Auto-scaling configuration

### 🔄 In Progress
- 🔄 Airflow DAGs for data pipeline
- 🔄 Grafana dashboards for visualization
- 🔄 CI/CD pipeline with GitHub Actions
- 🔄 MLflow experiment tracking integration

### ⏳ Future Enhancements
- ⏳ Model fine-tuning on custom e-commerce data
- ⏳ A/B testing framework
- ⏳ Advanced monitoring and alerting
- ⏳ Rate limiting and authentication

## Development Workflow

1. **Make code changes**
2. **Test locally:** `uvicorn src.api.main:app --reload`
3. **Build Docker image:** `docker build -t umartanvir/ad-generator-api:v4 .`
4. **Test container:** `docker run -p 8000:8000 umartanvir/ad-generator-api:v4`
5. **Push to Docker Hub:** `docker push umartanvir/ad-generator-api:v4`
6. **Update Kubernetes:** Edit `kubernetes/deployment.yaml` with new tag
7. **Deploy:** `kubectl apply -f kubernetes/deployment.yaml`
8. **Verify:** `kubectl get pods` and test the API

## Troubleshooting

### Pods stuck in Pending
```bash
kubectl describe pod <pod-name>
# Check Events section for issues
# Common: Insufficient CPU/memory - reduce resource requests
```

### Model fails to load
```bash
kubectl logs <pod-name>
# Check for missing dependencies (sentencepiece, protobuf)
```

### Service not accessible
```bash
kubectl get services
# Wait for EXTERNAL-IP to be assigned (2-3 minutes)
```

## Cost Optimization

**Current DigitalOcean costs:** ~$24/month (2 nodes @ $12/month each)

**With $200 credit:** 8+ months of free hosting

**To reduce costs:**
- Scale down to 1 node during development
- Use smaller node sizes
- Delete cluster when not actively developing

## License
This project is for educational purposes as part of MLOPS Fall 2025 coursework.

## Contact
- **GitHub:** [@UTChairman](https://github.com/UTChairman)
- **Repository:** [e-commerce-ad-creative-generator-UTChairman](https://github.com/MLOPS-Fall-2025/e-commerce-ad-creative-generator-UTChairman)

---

**Last Updated:** December 2024
**Status:** Production Ready ✅