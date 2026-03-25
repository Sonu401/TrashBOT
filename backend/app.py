from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import re
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load the trained model and vectorizer
try:
    model = joblib.load('spam_model.pkl')
    vectorizer = joblib.load('vectorizer.pkl')
    print("Model and vectorizer loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    vectorizer = None

def preprocess_text(text):
    """Preprocess the input text"""
    # Convert to lowercase
    text = text.lower()
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        'message': 'TrashBOT Email Spam Classifier API',
        'version': '1.0.0',
        'endpoints': {
            'predict': 'POST /predict - Predict if email is spam or not',
            'health': 'GET /health - Check API health'
        }
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    if model is not None and vectorizer is not None:
        return jsonify({
            'status': 'healthy',
            'model_loaded': True,
            'vectorizer_loaded': True
        })
    else:
        return jsonify({
            'status': 'unhealthy',
            'model_loaded': False,
            'vectorizer_loaded': False
        }), 500

@app.route('/predict', methods=['POST'])
def predict():
    """Predict if email is spam or not"""
    
    # Check if model is loaded
    if model is None or vectorizer is None:
        return jsonify({
            'error': 'Model not loaded. Please train the model first.'
        }), 500
    
    try:
        # Get the JSON data
        data = request.get_json()
        
        # Validate input
        if not data:
            return jsonify({
                'error': 'No JSON data provided'
            }), 400
        
        if 'message' not in data:
            return jsonify({
                'error': 'Missing "message" field in request'
            }), 400
        
        message = data['message']
        
        # Validate message
        if not message or not message.strip():
            return jsonify({
                'error': 'Message cannot be empty'
            }), 400
        
        # Preprocess the message
        processed_message = preprocess_text(message)
        
        # Vectorize the message
        message_vector = vectorizer.transform([processed_message])
        
        # Make prediction
        prediction = model.predict(message_vector)[0]
        prediction_proba = model.predict_proba(message_vector)[0]
        
        # Convert prediction to label
        prediction_label = 'Spam' if prediction == 1 else 'Not Spam'
        
        # Get confidence scores
        confidence_spam = float(prediction_proba[1])
        confidence_not_spam = float(prediction_proba[0])
        
        # Return response
        response = {
            'prediction': prediction_label,
            'confidence': {
                'spam': confidence_spam,
                'not_spam': confidence_not_spam
            },
            'processed_message': processed_message,
            'status': 'success'
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({
            'error': f'An error occurred during prediction: {str(e)}'
        }), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint not found',
        'available_endpoints': ['/', '/health', '/predict']
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error'
    }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
