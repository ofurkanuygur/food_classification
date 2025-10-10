from flask import Flask, request, render_template, jsonify
import os
from werkzeug.utils import secure_filename
from model_inference import FoodClassifier
import time
import logging

# Flask logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)8s | %(name)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

app = Flask(__name__)
logger = logging.getLogger('FlaskApp')

# Configuration
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}

# Create upload folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
logger.info(f"Upload folder ready: {app.config['UPLOAD_FOLDER']}")

# Load model
logger.info("=" * 80)
logger.info("Flask application starting...")
logger.info("=" * 80)
logger.info("Loading model...")
classifier = FoodClassifier()
logger.info("Model loaded successfully and ready!")
logger.info("=" * 80)

def allowed_file(filename):
    """Check if file extension is valid"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Upload photo and make prediction"""
    request_id = int(time.time() * 1000)  # Unique request ID
    logger.info(f"[REQ-{request_id}] New prediction request received")

    # File check
    if 'file' not in request.files:
        logger.warning(f"[REQ-{request_id}] No file found in request")
        return jsonify({'error': 'No file found'}), 400

    file = request.files['file']

    if file.filename == '':
        logger.warning(f"[REQ-{request_id}] Empty filename")
        return jsonify({'error': 'No file selected'}), 400

    logger.info(f"[REQ-{request_id}] File: {file.filename}")

    if not allowed_file(file.filename):
        logger.warning(f"[REQ-{request_id}] Invalid file format: {file.filename}")
        return jsonify({'error': 'Invalid file format. Only PNG, JPG, JPEG, GIF, BMP, WEBP are supported.'}), 400

    try:
        # Save file
        filename = secure_filename(file.filename)
        timestamp = str(int(time.time()))
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        save_start = time.time()
        file.save(filepath)
        save_time = time.time() - save_start

        file_size = os.path.getsize(filepath) / 1024  # KB
        logger.info(f"[REQ-{request_id}] File saved: {filename} ({file_size:.2f} KB, {save_time*1000:.2f}ms)")

        # Make prediction (with dynamic K)
        logger.info(f"[REQ-{request_id}] Starting prediction...")
        predict_start = time.time()
        predictions = classifier.predict(filepath, top_k=5, dynamic_k=True, confidence_threshold=0.01)
        predict_time = time.time() - predict_start

        logger.info(f"[REQ-{request_id}] Prediction completed ({predict_time*1000:.2f}ms)")
        logger.info(f"[REQ-{request_id}] Top prediction: {predictions[0]['class_name']} ({predictions[0]['confidence_percent']:.2f}%)")

        # Clean up file (optional)
        # os.remove(filepath)
        # logger.debug(f"[REQ-{request_id}] Temporary file deleted")

        total_time = time.time() - save_start
        logger.info(f"[REQ-{request_id}] Request completed (total: {total_time*1000:.2f}ms)")

        return jsonify({
            'success': True,
            'predictions': predictions,
            'filename': filename,
            'processing_time_ms': round(predict_time * 1000, 2),
            'file_size_kb': round(file_size, 2)
        })

    except Exception as e:
        logger.error(f"[REQ-{request_id}] Error occurred: {str(e)}")
        import traceback
        logger.error(f"[REQ-{request_id}] Stack trace:\n{traceback.format_exc()}")
        return jsonify({'error': f'Error during prediction: {str(e)}'}), 500

@app.route('/health')
def health():
    """Application health check"""
    logger.debug("Health check request received")
    model_info = classifier.get_model_info()
    return jsonify({
        'status': 'healthy',
        'model': 'loaded',
        'model_info': model_info
    })

@app.route('/model-info')
def model_info():
    """Detailed model information"""
    logger.debug("Model info request received")
    info = classifier.get_model_info()
    return jsonify(info)

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🍕 Food Classifier Application Starting...")
    print("="*50)
    print("\nOpen http://localhost:5001 in your browser\n")
    app.run(debug=True, host='0.0.0.0', port=5001)
