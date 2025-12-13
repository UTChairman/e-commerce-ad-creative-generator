FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies including cmake for sentencepiece
RUN apt-get update && apt-get install -y \
    git \
    build-essential \
    cmake \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install in stages to avoid timeouts
COPY requirements.txt .

# Install critical packages first (smaller, faster)
RUN pip install --no-cache-dir --timeout=1000 \
    fastapi==0.104.1 \
    uvicorn[standard]==0.24.0 \
    pydantic==2.5.0 \
    prometheus-client==0.19.0 \
    python-dotenv==1.0.0 \
    requests==2.31.0 \
    pandas==2.1.3 \
    sentencepiece==0.1.99

# Install ML packages (these are large)
RUN pip install --no-cache-dir --timeout=1000 \
    torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu

# Install transformers and related
RUN pip install --no-cache-dir --timeout=1000 \
    transformers==4.35.2 \
    datasets==2.15.0 \
    accelerate==0.25.0

# Copy application code
COPY src/ ./src/
COPY models/ ./models/

# Expose port
EXPOSE 8000

# Run the API
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]