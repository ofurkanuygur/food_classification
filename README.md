# 🍕 Food Classifier Web Application

AI-powered food recognition web application built with TensorFlow Lite.

## ✨ Features

- **TensorFlow Lite Model**: Fast inference with quantized INT8 model (20MB)
- **Automatic Input Detection**: Automatically detects and adapts to model input size (192x192)
- **Dynamic Top-K Prediction**: Intelligently shows 1-5 results based on confidence level
- **Ultra-Detailed Logging**: Comprehensive logging system with separate error logs
- **Quantization Support**: Automatic handling of both quantized (UINT8) and float (FLOAT32) models
- **REST API**: Clean Flask API with health checks and model info endpoints
- **Modern UI**: User-friendly drag & drop interface

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip

### Installation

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
├── .gitignore             # Git ignore rules
├── model/
│   ├── 1.tflite           # TFLite model (20MB)
│   └── labels.txt         # Class labels (CSV format)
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

**Maximum file size:** 16MB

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

### "Cannot set tensor: Got value of type FLOAT32 but expected type UINT8"

✅ **Fixed!** The application now automatically detects quantized models and applies correct preprocessing.

### Port 5001 already in use

```bash
# Change port in app.py (line 135)
app.run(debug=True, host='0.0.0.0', port=5002)
```

### Model file not found

Ensure the model file is in the correct location:
```bash
ls -lh model/1.tflite
```

## 📈 Performance

Typical inference times on MacBook Pro (M1):
- **Image preprocessing**: ~10-15ms
- **Model inference**: ~30-50ms
- **Total prediction**: ~50-75ms

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Model**: Google AIY Vision Team
- **Framework**: TensorFlow Lite
- **Dataset**: Google Food Images Collection

## 📚 Additional Documentation

- [CHANGELOG.md](CHANGELOG.md) - Detailed changelog and technical notes
- [DYNAMIC_TOPK.md](DYNAMIC_TOPK.md) - Dynamic top-K feature documentation
- [LABELS_GUIDE.md](LABELS_GUIDE.md) - Label file format and usage guide
- [GITIGNORE_INFO.md](GITIGNORE_INFO.md) - Git configuration information
