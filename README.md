# E-Commerce Ad Creative Generator with MLOps Pipeline

## Project Overview
This project automatically generates marketing creatives for e-commerce products using a fine-tuned T5 language model, with a complete MLOps pipeline including CI/CD, monitoring, and orchestration.

## Author
**UTChairman** - MLOPS Fall 2025

## Architecture Components
- **Data Pipeline**: Airflow orchestrates data ingestion and processing
- **Model**: Fine-tuned T5-small model for generating ad creatives
- **API**: FastAPI service for inference
- **Deployment**: Docker containers on Kubernetes
- **Monitoring**: Prometheus + Grafana for metrics and alerting
- **CI/CD**: GitHub Actions for automated testing and deployment
- **Experiment Tracking**: MLflow for model versioning and metrics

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
├── monitoring/
│   ├── prometheus/        # Prometheus configs
│   └── grafana/          # Grafana configs
├── models/                # Trained model storage
├── src/
│   ├── api/              # FastAPI inference service
│   ├── data_pipeline/    # Data processing scripts
│   └── model/            # Model training and inference
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container definition
└── README.md
```

## Technologies Used
- Python 3.12.6
- Transformers (Hugging Face T5)
- FastAPI & Uvicorn
- Docker & Kubernetes
- Apache Airflow
- MLflow
- Prometheus & Grafana
- GitHub Actions

## Setup Instructions

### Prerequisites
- Python 3.12+
- Docker Desktop
- Git 2.51.0+
- GitHub account
- Docker Hub account

### Local Development Setup

1. **Clone the repository:**
```bash
git clone https://github.com/MLOPS-Fall-2025/e-commerce-ad-creative-generator-UTChairman.git
cd e-commerce-ad-creative-generator-UTChairman
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows Git Bash: source venv/Scripts/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Start MLflow tracking server:**
```bash
mlflow server --host 0.0.0.0 --port 5000
```

5. **Train the model:**
```bash
python src/model/train.py
```

6. **Run the API locally:**
```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints
- `GET /` - Health check and API info
- `GET /health` - Kubernetes health probe
- `POST /generate` - Generate ad creative for a product
- `GET /metrics` - Prometheus metrics endpoint

### Example API Request
```bash
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Wireless Headphones",
    "description": "Premium noise-cancelling headphones with long battery life"
  }'
```

## MLflow Tracking
Access MLflow UI at `http://localhost:5000` after starting the tracking server.

## Docker Commands
```bash
# Build image
docker build -t utchairman/ad-generator-api:latest .

# Run container
docker run -p 8000:8000 utchairman/ad-generator-api:latest

# Push to Docker Hub
docker push utchairman/ad-generator-api:latest
```

## Kubernetes Deployment
```bash
# Apply all manifests
kubectl apply -f kubernetes/

# Check deployment status
kubectl get pods
kubectl get services

# Access API
kubectl port-forward service/ad-generator-service 8000:80
```

## Monitoring
- **Prometheus**: `http://localhost:9090`
- **Grafana**: `http://localhost:3000` (admin/admin)

## Project Status
🚧 **In Development**

### Completed
- ✅ Project structure setup
- ✅ Data preparation
- ✅ Requirements definition

### In Progress
- 🔄 Model training implementation
- 🔄 API development
- 🔄 Docker containerization

### Upcoming
- ⏳ Kubernetes deployment
- ⏳ CI/CD pipeline
- ⏳ Monitoring setup
- ⏳ Airflow orchestration

## License
This project is for educational purposes as part of MLOPS Fall 2025 coursework.

## Contact
GitHub: [@UTChairman](https://github.com/UTChairman)