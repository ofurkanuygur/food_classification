from flask import Flask, request, render_template, jsonify, session
import os
from werkzeug.utils import secure_filename
from model_inference import FoodClassifier
from game_system import FoodQuestGame
from troll_system import TrollSystem, process_troll_scan
import time
import logging
import uuid

# Flask logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)8s | %(name)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management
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

# Initialize Game System
logger.info("Initializing Food Quest game system...")
game = FoodQuestGame()
logger.info("Game system ready!")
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

# ========== GAME SYSTEM ROUTES ==========

@app.route('/game')
def game_dashboard():
    """Game dashboard page"""
    return render_template('game.html')

@app.route('/game/user/create', methods=['POST'])
def create_user():
    """Create a new game user"""
    data = request.get_json()
    username = data.get('username')

    if not username:
        return jsonify({'error': 'Username is required'}), 400

    user_id = game.create_user(username)

    if not user_id:
        return jsonify({'error': 'Username already exists'}), 400

    session['user_id'] = user_id
    logger.info(f"New game user created: {username} ({user_id})")

    return jsonify({
        'success': True,
        'user_id': user_id,
        'username': username
    })

@app.route('/game/user/<user_id>')
def get_user_stats(user_id):
    """Get user statistics"""
    stats = game.get_user_stats(user_id)

    if not stats:
        return jsonify({'error': 'User not found'}), 404

    return jsonify(stats)

@app.route('/game/predict', methods=['POST'])
def game_predict():
    """Upload photo and make prediction with game rewards"""
    request_id = int(time.time() * 1000)
    logger.info(f"[GAME-{request_id}] New game prediction request")

    # Get user_id from session or request
    user_id = request.form.get('user_id') or session.get('user_id')

    if not user_id:
        return jsonify({'error': 'User ID required for game mode'}), 400

    # File check
    if 'file' not in request.files:
        return jsonify({'error': 'No file found'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file format'}), 400

    try:
        # Save file
        filename = secure_filename(file.filename)
        timestamp = str(int(time.time()))
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        file.save(filepath)
        file_size = os.path.getsize(filepath) / 1024

        # Make prediction
        predict_start = time.time()
        predictions = classifier.predict(filepath, top_k=5, dynamic_k=True, confidence_threshold=0.01)
        predict_time = time.time() - predict_start

        # Get top prediction
        top_pred = predictions[0]
        food_name = top_pred['class_name']
        food_id = top_pred['class_id']
        confidence = top_pred['confidence']

        # Process game rewards
        game_result = game.process_food_scan(user_id, food_name, food_id, confidence)

        # Get user stats for troll system
        user_stats = game.get_user_stats(user_id)

        # Process with TROLL SYSTEM 😈
        scan_data = {
            'food_name': food_name,
            'confidence': confidence,
            'xp_earned': game_result['xp_earned'],
            'rarity': game_result['rarity']
        }
        troll_result = process_troll_scan(scan_data, user_stats)

        # Check for troll achievements
        for troll_achievement_key in troll_result['troll_achievements']:
            if troll_achievement_key in TrollSystem.TROLL_ACHIEVEMENTS:
                troll_ach = TrollSystem.TROLL_ACHIEVEMENTS[troll_achievement_key]
                # Add to game_result new_achievements if not already there
                if not game_result['new_achievements']:
                    game_result['new_achievements'] = []
                game_result['new_achievements'].append(troll_ach)

        logger.info(f"[GAME-{request_id}] Food: {food_name}, XP: +{game_result['xp_earned']}, Rarity: {game_result['rarity']}")
        logger.info(f"[GAME-{request_id}] AI says: {troll_result['ai_reaction']}")

        if troll_result['chaos_event']:
            logger.info(f"[GAME-{request_id}] 🎲 CHAOS! {troll_result['chaos_event']['name']}")

        if game_result['leveled_up']:
            logger.info(f"[GAME-{request_id}] 🎉 LEVEL UP! New level: {game_result['new_level']}")

        if game_result['new_achievements']:
            for achievement in game_result['new_achievements']:
                logger.info(f"[GAME-{request_id}] 🏆 Achievement unlocked: {achievement['name']}")

        return jsonify({
            'success': True,
            'predictions': predictions,
            'game_result': game_result,
            'troll_result': troll_result,  # TROLL DATA!
            'filename': filename,
            'processing_time_ms': round(predict_time * 1000, 2),
            'file_size_kb': round(file_size, 2)
        })

    except Exception as e:
        logger.error(f"[GAME-{request_id}] Error: {str(e)}")
        import traceback
        logger.error(f"[GAME-{request_id}] Stack trace:\n{traceback.format_exc()}")
        return jsonify({'error': f'Error during prediction: {str(e)}'}), 500

@app.route('/game/achievements/<user_id>')
def get_achievements(user_id):
    """Get user achievements"""
    achievements = game.get_user_achievements(user_id)
    return jsonify(achievements)

@app.route('/game/leaderboard')
def get_leaderboard():
    """Get global leaderboard"""
    limit = request.args.get('limit', 50, type=int)
    leaderboard = game.get_leaderboard(limit)
    return jsonify({'leaderboard': leaderboard})

@app.route('/game/collection/<user_id>')
def get_collection(user_id):
    """Get user's food collection"""
    collection = game.get_food_collection(user_id)
    return jsonify(collection)

@app.route('/game/regions')
def get_regions():
    """Get all game regions"""
    return jsonify({'regions': game.REGIONS})

@app.route('/game/achievements/all')
def get_all_achievements():
    """Get all available achievements"""
    return jsonify({'achievements': game.ACHIEVEMENTS})

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🍕 Food Classifier Application Starting...")
    print("="*50)
    print("\nOpen http://localhost:5001 in your browser\n")
    app.run(debug=True, host='0.0.0.0', port=5001)
