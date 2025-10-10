import tensorflow as tf
import numpy as np
from PIL import Image
import json
import logging
import time
import os
from pathlib import Path

# Logging configuration - both console and file
log_formatter = logging.Formatter(
    '%(asctime)s | %(levelname)8s | %(name)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(log_formatter)

# File handler - write all logs to file
os.makedirs('logs', exist_ok=True)
file_handler = logging.FileHandler('logs/food_classifier.log', mode='a', encoding='utf-8')
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(log_formatter)

# Error file handler - write only errors to separate file
error_handler = logging.FileHandler('logs/errors.log', mode='a', encoding='utf-8')
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(log_formatter)

# Root logger configuration
root_logger = logging.getLogger()
root_logger.setLevel(logging.DEBUG)
root_logger.addHandler(console_handler)
root_logger.addHandler(file_handler)
root_logger.addHandler(error_handler)

class FoodClassifier:
    def __init__(self, model_path='model/1.tflite', labels_path='model/labels.txt'):
        """
        Load and configure TFLite model

        Args:
            model_path: Path to TFLite model file
            labels_path: Path to class labels file
        """
        self.logger = logging.getLogger('FoodClassifier')
        self.logger.info("=" * 80)
        self.logger.info("FoodClassifier initializing...")
        self.logger.info("=" * 80)

        start_time = time.time()

        # Check model file existence
        if not os.path.exists(model_path):
            self.logger.error(f"Model file not found: {model_path}")
            raise FileNotFoundError(f"Model file not found: {model_path}")

        model_size = os.path.getsize(model_path) / (1024 * 1024)  # MB
        self.logger.info(f"Model file found: {model_path}")
        self.logger.info(f"Model size: {model_size:.2f} MB")

        # Load TFLite interpreter
        self.logger.debug("Loading TensorFlow Lite Interpreter...")
        try:
            self.interpreter = tf.lite.Interpreter(model_path=model_path)
            self.logger.info("Interpreter loaded successfully")
        except Exception as e:
            self.logger.error(f"Interpreter loading error: {str(e)}")
            raise

        # Allocate tensors
        self.logger.debug("Allocating tensors...")
        try:
            self.interpreter.allocate_tensors()
            self.logger.info("Tensors allocated successfully")
        except Exception as e:
            self.logger.error(f"Tensor allocation error: {str(e)}")
            raise

        # Get and analyze model input details
        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()

        self.logger.info("-" * 80)
        self.logger.info("MODEL INPUT DETAILS:")
        self.logger.info("-" * 80)
        self._log_tensor_details(self.input_details[0], "INPUT")

        self.logger.info("-" * 80)
        self.logger.info("MODEL OUTPUT DETAILS:")
        self.logger.info("-" * 80)
        self._log_tensor_details(self.output_details[0], "OUTPUT")

        # Automatically get input shape
        self.input_shape = self.input_details[0]['shape']
        self.height = int(self.input_shape[1])
        self.width = int(self.input_shape[2])
        self.channels = int(self.input_shape[3])

        self.logger.info("-" * 80)
        self.logger.info("AUTOMATIC INPUT SIZE SETTINGS:")
        self.logger.info("-" * 80)
        self.logger.info(f"  • Height: {self.height}px")
        self.logger.info(f"  • Width: {self.width}px")
        self.logger.info(f"  • Channels: {self.channels}")
        self.logger.info(f"  • Total input shape: {self.input_shape}")

        # Check quantization
        self._check_quantization()

        # Load label file
        self.labels = self._load_labels(labels_path)

        load_time = time.time() - start_time
        self.logger.info("=" * 80)
        self.logger.info(f"Model loaded successfully! Total time: {load_time:.3f} seconds")
        self.logger.info("=" * 80)

    def _log_tensor_details(self, tensor_detail, tensor_type="TENSOR"):
        """Log tensor details in detail"""
        self.logger.info(f"{tensor_type} Tensor Information:")
        self.logger.info(f"  • Name: {tensor_detail.get('name', 'N/A')}")
        self.logger.info(f"  • Index: {tensor_detail.get('index', 'N/A')}")
        self.logger.info(f"  • Shape: {tensor_detail.get('shape', 'N/A')}")
        self.logger.info(f"  • Dtype: {tensor_detail.get('dtype', 'N/A')}")

        # Show quantization parameters if available
        if 'quantization' in tensor_detail:
            quant = tensor_detail['quantization']
            self.logger.info(f"  • Quantization:")
            self.logger.info(f"    - Scale: {quant}")

    def _check_quantization(self):
        """Check if model is quantized"""
        input_dtype = self.input_details[0]['dtype']
        output_dtype = self.output_details[0]['dtype']

        self.logger.info("-" * 80)
        self.logger.info("QUANTIZATION STATUS:")
        self.logger.info("-" * 80)

        self.is_quantized = False
        if input_dtype == np.uint8 or input_dtype == np.int8:
            self.is_quantized = True
            self.logger.info("  ⚠️  Model is QUANTIZED (INT8)")
            self.logger.info(f"  • Input dtype: {input_dtype}")
            self.logger.info(f"  • Output dtype: {output_dtype}")

            # Get quantization parameters
            if 'quantization_parameters' in self.input_details[0]:
                scale = self.input_details[0]['quantization_parameters'].get('scales', [])
                zero_point = self.input_details[0]['quantization_parameters'].get('zero_points', [])
                self.logger.info(f"  • Input scale: {scale}")
                self.logger.info(f"  • Input zero point: {zero_point}")
        else:
            self.logger.info("  ✓ Model is FLOAT32 format (not quantized)")
            self.logger.info(f"  • Input dtype: {input_dtype}")
            self.logger.info(f"  • Output dtype: {output_dtype}")

    def _load_labels(self, labels_path):
        """Load label file (CSV or text format)"""
        self.logger.info("-" * 80)
        self.logger.info("LOADING LABEL FILE:")
        self.logger.info("-" * 80)

        labels = {}
        if os.path.exists(labels_path):
            try:
                with open(labels_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()

                # Check if first line is CSV header (id,name format)
                first_line = lines[0].strip()
                is_csv = ',' in first_line and ('id' in first_line.lower() or first_line[0].isdigit())

                if is_csv:
                    self.logger.debug(f"  ℹ️  CSV format detected")
                    # CSV format: id,name
                    for line in lines[1:]:  # Skip header
                        line = line.strip()
                        if not line:
                            continue

                        parts = line.split(',', 1)  # Split at first comma
                        if len(parts) == 2:
                            try:
                                idx = int(parts[0])
                                name = parts[1].strip()
                                # Skip background or empty names
                                if name and name != '__background__':
                                    labels[idx] = name
                                else:
                                    # Save background with special marker
                                    labels[idx] = name if name else f'Class_{idx}'
                            except ValueError:
                                self.logger.debug(f"  ⚠️  Invalid line skipped: {line[:50]}")
                                continue
                else:
                    self.logger.debug(f"  ℹ️  Text format detected")
                    # Text format: Each line is a class name
                    for idx, line in enumerate(lines):
                        label = line.strip()
                        if label:
                            labels[idx] = label

                if labels:
                    self.logger.info(f"  ✓ Label file found: {labels_path}")
                    self.logger.info(f"  • Format: {'CSV' if is_csv else 'Text'}")
                    self.logger.info(f"  • Total {len(labels)} classes loaded")

                    # Show first 5 valid classes (excluding background)
                    valid_labels = [name for name in labels.values() if name and name != '__background__'][:5]
                    self.logger.info(f"  • First 5 classes: {valid_labels}")

                    # Show some important indices
                    if 258 in labels:
                        self.logger.debug(f"  • Food_258 = {labels[258]}")
                    if 303 in labels:
                        self.logger.debug(f"  • Food_303 = {labels[303]}")
                    if 439 in labels:
                        self.logger.debug(f"  • Food_439 = {labels[439]}")

                    return labels
                else:
                    self.logger.warning(f"  ⚠️  Label file is empty!")
                    return {}

            except Exception as e:
                self.logger.warning(f"  ⚠️  Could not read label file: {str(e)}")
                self.logger.debug(f"  • Error details: {type(e).__name__}")
                import traceback
                self.logger.debug(f"  • Stack trace:\n{traceback.format_exc()}")
                self.logger.info("  • Will use default 'Food_<id>' names")
                return {}
        else:
            self.logger.info(f"  ℹ️  Label file not found: {labels_path}")
            self.logger.info("  • Will use default 'Food_<id>' names")
            return {}

    def preprocess_image(self, image_path):
        """
        Convert image to model-ready format

        Args:
            image_path: Path to image file to process

        Returns:
            numpy array: Model-ready input tensor
        """
        self.logger.debug("=" * 60)
        self.logger.debug("IMAGE PREPROCESSING STARTING...")
        self.logger.debug("=" * 60)

        preprocess_start = time.time()

        # Check file existence
        if not os.path.exists(image_path):
            self.logger.error(f"Image file not found: {image_path}")
            raise FileNotFoundError(f"Image file not found: {image_path}")

        file_size = os.path.getsize(image_path) / 1024  # KB
        self.logger.debug(f"Image file: {image_path}")
        self.logger.debug(f"File size: {file_size:.2f} KB")

        # 1. Open image
        try:
            self.logger.debug("Step 1: Opening image...")
            img = Image.open(image_path)
            original_size = img.size
            original_mode = img.mode
            self.logger.debug(f"  ✓ Original size: {original_size} (width x height)")
            self.logger.debug(f"  ✓ Original mode: {original_mode}")
        except Exception as e:
            self.logger.error(f"Image opening error: {str(e)}")
            raise

        # 2. Convert to RGB
        self.logger.debug("Step 2: Converting to RGB format...")
        if img.mode != 'RGB':
            img = img.convert('RGB')
            self.logger.debug(f"  ✓ Converted {original_mode} -> RGB")
        else:
            self.logger.debug("  ✓ Already in RGB format")

        # 3. Resize operation
        self.logger.debug(f"Step 3: Resizing to model input size...")
        self.logger.debug(f"  • Target size: {self.width}x{self.height}")
        resize_start = time.time()
        img_resized = img.resize((self.width, self.height), Image.Resampling.BILINEAR)
        resize_time = time.time() - resize_start
        self.logger.debug(f"  ✓ Resize completed ({resize_time*1000:.2f}ms)")
        self.logger.debug(f"  • New size: {img_resized.size}")

        # 4. Convert to NumPy array and process according to quantization
        self.logger.debug("Step 4: Converting to NumPy array...")

        # Check if model is quantized
        expected_dtype = self.input_details[0]['dtype']
        self.logger.debug(f"  • Model expected dtype: {expected_dtype}")

        if self.is_quantized and expected_dtype == np.uint8:
            # QUANTIZED MODEL - UINT8 input expected
            self.logger.debug("  ℹ️  QUANTIZED MODEL detected - UINT8 preprocessing")

            # Get directly as UINT8 (0-255 range)
            img_array = np.array(img_resized, dtype=np.uint8)

            self.logger.debug(f"  ✓ Array shape: {img_array.shape}")
            self.logger.debug(f"  ✓ Array dtype: {img_array.dtype}")
            self.logger.debug(f"  • Min value: {img_array.min()}")
            self.logger.debug(f"  • Max value: {img_array.max()}")
            self.logger.debug(f"  • Mean: {img_array.mean():.2f}")
            self.logger.debug(f"  ✓ UINT8 format - Normalization NOT REQUIRED")

        else:
            # FLOAT MODEL - Normal preprocessing
            self.logger.debug("  ℹ️  FLOAT MODEL detected - FLOAT32 preprocessing")

            img_array = np.array(img_resized, dtype=np.float32)
            self.logger.debug(f"  ✓ Array shape: {img_array.shape}")
            self.logger.debug(f"  ✓ Array dtype: {img_array.dtype}")
            self.logger.debug(f"  • Min value: {img_array.min():.2f}")
            self.logger.debug(f"  • Max value: {img_array.max():.2f}")
            self.logger.debug(f"  • Mean: {img_array.mean():.2f}")

            # 5. Normalization (only for float models)
            self.logger.debug("Step 5: Normalizing (0-1 range)...")
            img_array = img_array / 255.0
            self.logger.debug(f"  ✓ Normalization completed")
            self.logger.debug(f"  • Min value: {img_array.min():.4f}")
            self.logger.debug(f"  • Max value: {img_array.max():.4f}")
            self.logger.debug(f"  • Mean: {img_array.mean():.4f}")
            self.logger.debug(f"  • Std deviation: {img_array.std():.4f}")

        # 6. Add batch dimension
        self.logger.debug("Step 6: Adding batch dimension...")
        img_array = np.expand_dims(img_array, axis=0)
        self.logger.debug(f"  ✓ Final shape: {img_array.shape}")
        self.logger.debug(f"  ✓ Expected shape: {self.input_shape}")

        # Shape check
        if tuple(img_array.shape) != tuple(self.input_shape):
            self.logger.warning(f"  ⚠️  Shape mismatch detected!")
            self.logger.warning(f"  • Expected: {self.input_shape}")
            self.logger.warning(f"  • Current: {img_array.shape}")

        preprocess_time = time.time() - preprocess_start
        self.logger.debug("=" * 60)
        self.logger.debug(f"PREPROCESSING COMPLETED - Time: {preprocess_time*1000:.2f}ms")
        self.logger.debug("=" * 60)

        return img_array

    def predict(self, image_path, top_k=5, dynamic_k=True, confidence_threshold=0.01):
        """
        Make prediction on image

        Args:
            image_path: Path to image for prediction
            top_k: Maximum number of top predictions to return
            dynamic_k: If True, automatically adjust based on confidence score
            confidence_threshold: Minimum confidence threshold (below this won't be shown)

        Returns:
            list: List of prediction results
        """
        self.logger.info("=" * 80)
        self.logger.info(f"PREDICTION STARTING: {os.path.basename(image_path)}")
        self.logger.info("=" * 80)

        total_start = time.time()

        try:
            # 1. Preprocess image
            self.logger.info("Step 1/4: Image preprocessing...")
            input_data = self.preprocess_image(image_path)

            # 2. Set input tensor to model
            self.logger.info("Step 2/4: Loading input tensor to model...")

            # Detailed input tensor checks
            self.logger.debug("  • Input tensor checks:")
            self.logger.debug(f"    - Input data shape: {input_data.shape}")
            self.logger.debug(f"    - Input data dtype: {input_data.dtype}")
            self.logger.debug(f"    - Expected shape: {self.input_shape}")
            self.logger.debug(f"    - Expected dtype: {self.input_details[0]['dtype']}")

            # Check shape and dtype compatibility
            if tuple(input_data.shape) != tuple(self.input_shape):
                error_msg = f"Shape mismatch! Expected: {self.input_shape}, Got: {input_data.shape}"
                self.logger.error(f"  ❌ {error_msg}")
                raise ValueError(error_msg)

            if input_data.dtype != self.input_details[0]['dtype']:
                error_msg = (f"Dtype mismatch! Expected: {self.input_details[0]['dtype']}, "
                           f"Got: {input_data.dtype}")
                self.logger.error(f"  ❌ {error_msg}")
                self.logger.error(f"  💡 Tip: If model is quantized (UINT8), don't normalize!")
                raise ValueError(error_msg)

            set_start = time.time()
            try:
                self.interpreter.set_tensor(self.input_details[0]['index'], input_data)
                set_time = time.time() - set_start
                self.logger.debug(f"  ✓ Set tensor completed ({set_time*1000:.2f}ms)")
            except Exception as e:
                self.logger.error("  ❌ Set tensor ERROR!")
                self.logger.error(f"  • Error: {str(e)}")
                self.logger.error(f"  • Input shape: {input_data.shape}")
                self.logger.error(f"  • Input dtype: {input_data.dtype}")
                self.logger.error(f"  • Expected dtype: {self.input_details[0]['dtype']}")
                raise

            # 3. Run model inference
            self.logger.info("Step 3/4: Running model inference...")
            invoke_start = time.time()
            self.interpreter.invoke()
            invoke_time = time.time() - invoke_start
            self.logger.info(f"  ✓ Inference completed ({invoke_time*1000:.2f}ms)")

            # 4. Get and process results
            self.logger.info("Step 4/4: Processing results...")
            output_data = self.interpreter.get_tensor(self.output_details[0]['index'])

            self.logger.debug(f"  • Raw output shape: {output_data.shape}")
            self.logger.debug(f"  • Raw output dtype: {output_data.dtype}")

            # Dequantize if output is quantized
            output_dtype = self.output_details[0]['dtype']
            if output_dtype == np.uint8:
                self.logger.debug("  ℹ️  Output QUANTIZED (UINT8) - Dequantizing...")

                # Get quantization parameters
                output_quant_params = self.output_details[0].get('quantization_parameters', {})
                output_scale = output_quant_params.get('scales', [1.0])[0]
                output_zero_point = output_quant_params.get('zero_points', [0])[0]

                self.logger.debug(f"  • Output scale: {output_scale}")
                self.logger.debug(f"  • Output zero point: {output_zero_point}")

                # Dequantize: real_value = scale * (quantized_value - zero_point)
                predictions = output_scale * (output_data[0].astype(np.float32) - output_zero_point)

                self.logger.debug(f"  ✓ Dequantization completed")
            else:
                self.logger.debug("  ℹ️  Output in FLOAT format - Dequantization NOT REQUIRED")
                predictions = output_data[0]

            self.logger.debug(f"  • Final predictions shape: {predictions.shape}")
            self.logger.debug(f"  • Final predictions dtype: {predictions.dtype}")
            self.logger.debug(f"  • Total number of classes: {len(predictions)}")
            self.logger.debug(f"  • Min prediction: {predictions.min():.6f}")
            self.logger.debug(f"  • Max prediction: {predictions.max():.6f}")
            self.logger.debug(f"  • Predictions sum: {predictions.sum():.6f}")

            # Softmax check (is sum close to 1?)
            if abs(predictions.sum() - 1.0) > 0.01:
                self.logger.debug(f"  ℹ️  Output may not be softmax (sum: {predictions.sum():.4f})")
                self.logger.debug(f"  • Checking if softmax can be applied...")
            else:
                self.logger.debug(f"  ✓ Output is in softmax format")

            # Get top_k highest predictions
            self.logger.debug(f"  • Getting top-{top_k} predictions...")
            top_indices = np.argsort(predictions)[-top_k:][::-1]

            # Collect all results
            all_results = []
            for idx in top_indices:
                confidence = float(predictions[idx])
                class_name = self.labels.get(idx, f'Food_{idx}')

                all_results.append({
                    'class_id': int(idx),
                    'class_name': class_name,
                    'confidence': confidence,
                    'confidence_percent': confidence * 100
                })

            # Dynamic K calculation
            if dynamic_k and all_results:
                top_confidence = all_results[0]['confidence']

                # Determine how many results to show based on confidence score
                if top_confidence >= 0.90:
                    # 90%+ → Very confident, show only top 1-2
                    suggested_k = 1
                    confidence_level = "VERY HIGH"
                elif top_confidence >= 0.70:
                    # 70-90% → Confident, show top 2
                    suggested_k = 2
                    confidence_level = "HIGH"
                elif top_confidence >= 0.50:
                    # 50-70% → Medium, show top 3
                    suggested_k = 3
                    confidence_level = "MEDIUM"
                else:
                    # Below 50% → Uncertain, show top 5
                    suggested_k = 5
                    confidence_level = "LOW"

                self.logger.info(f"  • Confidence level: {confidence_level} ({top_confidence*100:.1f}%)")
                self.logger.info(f"  • Dynamic K: {suggested_k} results will be shown")

                # Filter by threshold
                results = [r for r in all_results[:suggested_k]
                          if r['confidence'] >= confidence_threshold]
            else:
                # Dynamic K off, just filter by threshold
                results = [r for r in all_results
                          if r['confidence'] >= confidence_threshold]

            # Guarantee at least 1 result
            if not results and all_results:
                results = [all_results[0]]
                self.logger.warning(f"  ⚠️  All results below threshold, showing highest")

            self.logger.info("-" * 80)
            self.logger.info(f"TOP {len(results)} PREDICTION RESULTS:")
            self.logger.info("-" * 80)

            for rank, result in enumerate(results, 1):
                confidence = result['confidence']
                class_name = result['class_name']

                # Log prediction results
                conf_bar = "█" * int(confidence * 30)
                self.logger.info(f"  {rank}. [{conf_bar:<30}] {confidence*100:6.2f}% - {class_name}")

            total_time = time.time() - total_start
            self.logger.info("=" * 80)
            self.logger.info(f"PREDICTION COMPLETED")
            self.logger.info(f"  • Total time: {total_time*1000:.2f}ms")
            self.logger.info(f"  • Inference time: {invoke_time*1000:.2f}ms")
            self.logger.info(f"  • Highest confidence: {results[0]['confidence_percent']:.2f}%")
            self.logger.info(f"  • Prediction: {results[0]['class_name']}")
            self.logger.info("=" * 80)

            return results

        except Exception as e:
            self.logger.error("=" * 80)
            self.logger.error("ERROR OCCURRED DURING PREDICTION!")
            self.logger.error("=" * 80)
            self.logger.error(f"Error type: {type(e).__name__}")
            self.logger.error(f"Error message: {str(e)}")
            self.logger.error(f"Image: {image_path}")
            import traceback
            self.logger.error(f"Stack trace:\n{traceback.format_exc()}")
            raise

    def get_model_info(self):
        """Return model information"""
        return {
            'input_shape': self.input_shape.tolist(),
            'height': self.height,
            'width': self.width,
            'channels': self.channels,
            'is_quantized': self.is_quantized,
            'num_classes': len(self.labels) if self.labels else 'Unknown',
            'input_dtype': str(self.input_details[0]['dtype']),
            'output_dtype': str(self.output_details[0]['dtype'])
        }

if __name__ == '__main__':
    """
    Test mode when run directly
    """
    print("\n" + "=" * 80)
    print("FOOD CLASSIFIER - TEST MODE")
    print("=" * 80)

    # Initialize classifier
    classifier = FoodClassifier()

    # Show model information
    info = classifier.get_model_info()
    print("\n" + "=" * 80)
    print("MODEL INFORMATION:")
    print("=" * 80)
    for key, value in info.items():
        print(f"  • {key}: {value}")

    print("\n" + "=" * 80)
    print("Enter a test image path (or press Enter):")
    test_image = input("> ").strip()

    if test_image and os.path.exists(test_image):
        print("\nMaking prediction...")
        results = classifier.predict(test_image, top_k=5)

        print("\n" + "=" * 80)
        print("RESULTS:")
        print("=" * 80)
        for i, result in enumerate(results, 1):
            print(f"{i}. {result['class_name']}: {result['confidence_percent']:.2f}%")
    else:
        print("\nNo test image specified or not found. Model loading test only.")

    print("\n" + "=" * 80)
    print("Test completed!")
    print("=" * 80)
