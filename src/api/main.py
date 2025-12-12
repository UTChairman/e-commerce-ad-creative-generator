from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import time
import sys
import os

# Add parent directory to path to import inference module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model.inference import AdCreativeGenerator

# Initialize FastAPI app
app = FastAPI(
    title="Ad Creative Generator API",
    description="Generate marketing creatives for e-commerce products",
    version="1.0.0"
)

# Prometheus metrics
REQUEST_COUNT = Counter('api_requests_total', 'Total API requests', ['endpoint', 'status'])
REQUEST_LATENCY = Histogram('api_request_latency_seconds', 'API request latency')
GENERATION_SUCCESS = Counter('generation_success_total', 'Successful generations')
GENERATION_FAILURE = Counter('generation_failure_total', 'Failed generations')

# Load model at startup
generator = None

@app.on_event("startup")
async def startup_event():
    """Load the model when the API starts"""
    global generator
    try:
        generator = AdCreativeGenerator(model_path="./models/t5-ad-generator")
        print("Model loaded successfully!")
    except Exception as e:
        print(f"Error loading model: {e}")
        print("API will start but model may not be available")

# Request/Response models
class ProductInput(BaseModel):
    product_name: str
    description: str
    max_length: int = 128

class AdCreativeResponse(BaseModel):
    product_name: str
    generated_ad: str
    generation_time: float

@app.get("/")
async def root():
    """Health check endpoint"""
    REQUEST_COUNT.labels(endpoint='/', status='success').inc()
    return {
        "message": "Ad Creative Generator API",
        "status": "running",
        "model_loaded": generator is not None
    }

@app.get("/health")
async def health():
    """Health check for Kubernetes"""
    if generator is None:
        REQUEST_COUNT.labels(endpoint='/health', status='error').inc()
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    REQUEST_COUNT.labels(endpoint='/health', status='success').inc()
    return {"status": "healthy"}

@app.post("/generate", response_model=AdCreativeResponse)
async def generate_ad(product: ProductInput):
    """Generate an ad creative for a product"""
    start_time = time.time()
    
    try:
        if generator is None:
            REQUEST_COUNT.labels(endpoint='/generate', status='error').inc()
            GENERATION_FAILURE.inc()
            raise HTTPException(status_code=503, detail="Model not loaded")
        
        # Generate ad
        generated_ad = generator.generate_ad(
            product.product_name,
            product.description,
            product.max_length
        )
        
        generation_time = time.time() - start_time
        
        # Update metrics
        REQUEST_COUNT.labels(endpoint='/generate', status='success').inc()
        REQUEST_LATENCY.observe(generation_time)
        GENERATION_SUCCESS.inc()
        
        return AdCreativeResponse(
            product_name=product.product_name,
            generated_ad=generated_ad,
            generation_time=generation_time
        )
    
    except Exception as e:
        REQUEST_COUNT.labels(endpoint='/generate', status='error').inc()
        GENERATION_FAILURE.inc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint"""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)