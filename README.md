# 🍕 Food Classifier Web Application

AI-powered food recognition web application built with TensorFlow Lite and Flask.

[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/python-3.8+-green.svg)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/tensorflow-lite-orange.svg)](https://www.tensorflow.org/lite)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## ✨ Features

- **TensorFlow Lite Model**: Fast inference with quantized INT8 model (20MB)
- **Automatic Input Detection**: Automatically detects and adapts to model input size (192x192)
- **Dynamic Top-K Prediction**: Intelligently shows 1-5 results based on confidence level
- **Ultra-Detailed Logging**: Comprehensive logging system with separate error logs
- **Quantization Support**: Automatic handling of both quantized (UINT8) and float (FLOAT32) models
- **REST API**: Clean Flask API with health checks and model info endpoints
- **Modern UI**: User-friendly drag & drop interface
- **Docker Support**: Fully containerized with Docker and Docker Compose

## 🚀 Quick Start

### Option 1: Docker (Recommended) 🐳

The fastest way to get started:

```bash
# Clone the repository
git clone https://github.com/ofurkanuygur/food_classification.git
cd food_classification

# Run with Docker Compose
docker-compose up

# Open http://localhost:5001 in your browser
```

### Option 2: Local Python Setup

#### Prerequisites

- Python 3.8+
- pip

#### Installation Steps

1. **Clone the repository**
```bash
git clone https://github.com/ofurkanuygur/food_classification.git
cd food_classification
```

2. **Create virtual environment**
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

5. **Open in browser**
```
http://localhost:5001
```

---

## 🐳 Docker Deployment

Docker makes deployment simple and consistent across all platforms. The application is fully containerized with all dependencies included.

### Using Docker Compose (Recommended)

Docker Compose provides the easiest deployment experience:

```bash
# Build and run (first time)
docker-compose up --build

# Run in detached mode (background)
docker-compose up -d

# View logs in real-time
docker-compose logs -f

# Stop the application
docker-compose down

# Stop and remove volumes (clean reset)
docker-compose down -v
```

After running, open `http://localhost:5001` in your browser.

### Using Docker CLI

For more control, use Docker commands directly:

```bash
# Build the Docker image
docker build -t food-classifier:latest .

# Run the container
docker run -d \
  --name food-classifier \
  -p 5001:5001 \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/logs:/app/logs \
  food-classifier:latest

# View container logs
docker logs -f food-classifier

# Stop and remove the container
docker stop food-classifier && docker rm food-classifier
```

### Useful Docker Commands

```bash
# Check running containers
docker ps

# Check container health status
docker inspect --format='{{.State.Health.Status}}' food-classifier

# Access container shell (debugging)
docker exec -it food-classifier /bin/bash

# View resource usage (CPU, Memory)
docker stats food-classifier

# Restart the container
docker restart food-classifier

# View container details
docker inspect food-classifier
```

### Docker Image Details

- **Base Image**: `python:3.11-slim`
- **Image Size**: ~500MB (with TensorFlow Lite)
- **Architecture**: Multi-platform (linux/amd64, linux/arm64)
- **Health Check**: Automatic every 30 seconds
- **Volumes**:
  - `/app/uploads` - Persistent storage for uploaded images
  - `/app/logs` - Application logs
- **Port**: 5001

### Environment Variables (Optional)

You can customize the container with environment variables:

```bash
docker run -d \
  --name food-classifier \
  -p 5001:5001 \
  -e FLASK_ENV=production \
  -e MAX_CONTENT_LENGTH=33554432 \
  food-classifier:latest
```

### Docker Best Practices

1. **Production Deployment**: Use `docker-compose up -d` for detached mode
2. **Persistent Data**: Always mount volumes for uploads and logs
3. **Health Monitoring**: Check container health regularly
4. **Resource Limits**: Add resource constraints in production:

```yaml
# docker-compose.yml
services:
  food-classifier:
    # ... other config
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
        reservations:
          cpus: '1'
          memory: 1G
```

## 📊 Model Information

- **Model**: Google AIY Vision Classifier Food v1
- **Framework**: TensorFlow Lite
- **Format**: Quantized INT8
- **Input Size**: 192x192x3
- **Output Classes**: 2024 food categories
- **Model Size**: 20.17 MB
- **Source**: [Kaggle - Google AIY Models](https://www.kaggle.com/models/google/aiy/tfLite/aiy-vision-classifier-food-v1)

## 🎯 Dynamic Top-K Feature

The application intelligently adjusts the number of results shown based on confidence:

| Confidence Level | Results Shown | Status |
|-----------------|---------------|--------|
| ≥ 90% (VERY HIGH) | 1 result | ✓ Very confident |
| 70-90% (HIGH) | 2 results | ✓ Confident |
| 50-70% (MEDIUM) | 3 results | ⚠️ Medium |
| < 50% (LOW) | 5 results | ❌ Uncertain |

## 📡 API Endpoints

### `POST /predict`
Upload an image and get predictions.

**Request:**
```bash
curl -X POST -F "file=@pizza.jpg" http://localhost:5001/predict
```

**Response:**
```json
{
  "success": true,
  "predictions": [
    {
      "class_id": 439,
      "class_name": "Macaroni and cheese",
      "confidence": 0.9805,
      "confidence_percent": 98.05
    }
  ],
  "filename": "1728594123_pizza.jpg",
  "processing_time_ms": 45.23,
  "file_size_kb": 234.56
}
```

### `GET /health`
Check application health and model status.

**Response:**
```json
{
  "status": "healthy",
  "model": "loaded",
  "model_info": {
    "input_shape": [1, 192, 192, 3],
    "is_quantized": true,
    "num_classes": 2024
  }
}
```

### `GET /model-info`
Get detailed model information.

## 🏗️ Project Structure

```
food-classifier-app/
├── app.py                  # Flask application
├── model_inference.py      # Model inference logic
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker image configuration
├── docker-compose.yml     # Docker Compose configuration
├── .dockerignore          # Docker ignore rules
├── .gitignore             # Git ignore rules
├── README.md              # This file
├── model/
│   ├── 1.tflite           # TFLite model (20MB)
│   └── labels.txt         # Class labels (2024 categories)
├── logs/
│   ├── food_classifier.log # All logs (DEBUG level)
│   └── errors.log         # Error logs only
├── uploads/               # Uploaded images (gitignored)
└── templates/
    └── index.html         # Web interface
```

## 🔧 Configuration

### Model Configuration

Edit `model_inference.py`:

```python
classifier = FoodClassifier(
    model_path='model/1.tflite',
    labels_path='model/labels.txt'
)
```

### Dynamic K Thresholds

Adjust confidence thresholds in `model_inference.py` (line 487):

```python
if top_confidence >= 0.90:    # Very high confidence
    suggested_k = 1
elif top_confidence >= 0.70:  # High confidence
    suggested_k = 2
elif top_confidence >= 0.50:  # Medium confidence
    suggested_k = 3
else:                          # Low confidence
    suggested_k = 5
```

## 📝 Logging

The application provides comprehensive logging:

### Console Output (INFO level)
- Model loading progress
- Prediction steps
- Performance metrics

### File: `logs/food_classifier.log` (DEBUG level)
- Detailed preprocessing steps
- Tensor information
- Shape and dtype checks
- Timing information

### File: `logs/errors.log` (ERROR level only)
- Detailed error messages
- Stack traces
- Input/output information
- Debugging hints

**View logs in real-time:**
```bash
# All logs
tail -f logs/food_classifier.log

# Errors only
tail -f logs/errors.log

# Filter for specific info
tail -f logs/food_classifier.log | grep "PREDICTION"
```

## 🎨 Supported Image Formats

- PNG (.png)
- JPEG (.jpg, .jpeg)
- GIF (.gif)
- BMP (.bmp)
- WebP (.webp)

**Maximum file size:** 16MB

**Note:** The application automatically handles image preprocessing, resizing, and format conversion.

## 🧪 Testing

### Test the model directly

```bash
python model_inference.py
```

Then enter an image path when prompted.

### Test with sample prediction

```python
from model_inference import FoodClassifier

classifier = FoodClassifier()
results = classifier.predict('path/to/image.jpg', top_k=5, dynamic_k=True)

for result in results:
    print(f"{result['class_name']}: {result['confidence_percent']:.2f}%")
```

## 🐛 Troubleshooting

### Docker Issues

#### Port 5001 already in use

If port 5001 is already in use by another application:

```bash
# Option 1: Stop the other application
lsof -ti:5001 | xargs kill -9

# Option 2: Use a different port
# Edit docker-compose.yml and change "5001:5001" to "5002:5001"
```

#### Container fails to start

Check container logs:
```bash
docker logs food-classifier
# or with docker-compose
docker-compose logs
```

#### Permission denied on volumes

If you get permission errors with mounted volumes:
```bash
# Fix permissions for uploads and logs directories
sudo chmod -R 777 uploads logs
```

#### Container health check failing

Wait 30-40 seconds for the model to load, then check:
```bash
docker inspect --format='{{.State.Health.Status}}' food-classifier
# Should show: healthy
```

#### Out of memory error

Increase Docker memory limit in Docker Desktop settings or add to docker-compose.yml:
```yaml
deploy:
  resources:
    limits:
      memory: 2G
```

### Application Issues

#### "Cannot set tensor: Got value of type FLOAT32 but expected type UINT8"

✅ **Fixed!** The application now automatically detects quantized models and applies correct preprocessing.

#### Port 5001 already in use (Local Python)

```bash
# Change port in app.py (line 135)
app.run(debug=True, host='0.0.0.0', port=5002)
```

#### Model file not found

Ensure the model file is in the correct location:
```bash
ls -lh model/1.tflite
# Should show: 20.17 MB file
```

#### Slow predictions

- First prediction is always slower (model loading)
- Check system resources: `docker stats` or `top`
- Ensure TensorFlow Lite is installed correctly

## 📈 Performance

### Inference Times

Typical inference times on different platforms:

| Platform | Preprocessing | Inference | Total |
|----------|--------------|-----------|-------|
| MacBook Pro M1 | ~10-15ms | ~30-50ms | ~50-75ms |
| Intel i7 (Docker) | ~15-20ms | ~40-60ms | ~70-90ms |
| Raspberry Pi 4 | ~50-80ms | ~150-200ms | ~250-300ms |

**Optimization Tips:**
- First prediction is always slower due to model initialization
- Subsequent predictions are faster due to caching
- Use production mode for better performance
- Consider GPU acceleration for batch processing

### Resource Usage

Docker container typical resource consumption:

- **Memory**: 300-500 MB
- **CPU**: 5-10% idle, 80-100% during inference
- **Disk**: ~500 MB (image) + uploads + logs

## 🚢 Production Deployment

### Recommended Setup

For production environments, consider:

1. **Reverse Proxy**: Use Nginx or Traefik
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

2. **HTTPS**: Add SSL certificate with Let's Encrypt
3. **Monitoring**: Use Prometheus + Grafana or similar
4. **Scaling**: Use Docker Swarm or Kubernetes for multiple replicas
5. **Load Balancing**: Distribute traffic across multiple containers

### Cloud Deployment

The Docker setup works on all major cloud providers:

- **AWS**: ECS, EKS, or EC2
- **Google Cloud**: Cloud Run, GKE, or Compute Engine
- **Azure**: Container Instances or AKS
- **DigitalOcean**: App Platform or Droplets
- **Heroku**: Container Registry

## ❓ FAQ

**Q: Can I use my own TensorFlow Lite model?**
A: Yes! Replace `model/1.tflite` and `model/labels.txt` with your own model files.

**Q: Does it support GPU acceleration?**
A: Currently uses TensorFlow Lite CPU. For GPU support, modify Dockerfile to use tensorflow-gpu.

**Q: Can I process multiple images at once?**
A: The API processes one image per request. For batch processing, send multiple parallel requests.

**Q: Is there a rate limit?**
A: No built-in rate limiting. Add nginx rate limiting for production use.

**Q: Can I run this on Raspberry Pi?**
A: Yes! The Docker image supports ARM architecture. Performance will be slower.

**Q: How do I update the model?**
A: Replace the model files and rebuild the Docker image: `docker-compose up --build`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Model**: Google AIY Vision Team
- **Framework**: TensorFlow Lite
- **Dataset**: Google Food Images Collection
