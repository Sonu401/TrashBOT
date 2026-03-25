# TrashBOT Email Spam Classifier

A full-stack email spam classification application with a React frontend and Python ML backend.

## Project Structure

```
TrashBOT/
├── backend/                    # Python Flask API
│   ├── app.py                 # Flask API server
│   ├── train_model.py         # ML model training script
│   ├── requirements.txt       # Python dependencies
│   ├── spam_model.pkl         # Trained ML model
│   └── vectorizer.pkl         # TF-IDF vectorizer
└── TrashBOT/
    └── email-spam-classifier/  # React frontend
        ├── src/
        │   ├── api/
        │   │   └── spamApi.js  # API service functions
        │   ├── components/
        │   │   └── EmailInput.js # Updated to call API
        │   └── ...
        └── package.json
```

## Features

- **Machine Learning Model**: Naive Bayes classifier with TF-IDF vectorization
- **REST API**: Flask backend with `/predict` endpoint
- **React Frontend**: Modern UI with real-time classification
- **Error Handling**: Comprehensive error handling and validation
- **CORS Support**: Cross-origin requests enabled
- **Responsive Design**: Works on all devices

## Setup Instructions

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Train the ML model**
   ```bash
   python train_model.py
   ```
   This will create `spam_model.pkl` and `vectorizer.pkl`

6. **Start the API server**
   ```bash
   python app.py
   ```
   The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd TrashBOT/email-spam-classifier
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set environment variable** (optional)
   ```bash
   # For production API URL
   REACT_APP_API_URL=http://your-backend-url.com
   ```

4. **Start the development server**
   ```bash
   npm start
   ```
   The app will be available at `http://localhost:3000`

## API Endpoints

### POST /predict
Classify an email as spam or not spam.

**Request:**
```json
{
  "message": "Your email text here..."
}
```

**Response:**
```json
{
  "prediction": "Spam" | "Not Spam",
  "confidence": {
    "spam": 0.85,
    "not_spam": 0.15
  },
  "processed_message": "processed text",
  "status": "success"
}
```

### GET /health
Check if the API is running and model is loaded.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "vectorizer_loaded": true
}
```

### GET /
API information and available endpoints.

## Usage

1. **Start both servers**
   - Backend: `python app.py` (port 5000)
   - Frontend: `npm start` (port 3000)

2. **Open the app**
   - Navigate to `http://localhost:3000`

3. **Classify emails**
   - Paste email text in the textarea
   - Click "Classify Email"
   - View results with confidence scores

## Model Details

- **Algorithm**: Multinomial Naive Bayes
- **Feature Extraction**: TF-IDF Vectorizer (max 3000 features)
- **Training Data**: Sample dataset with spam and legitimate emails
- **Accuracy**: ~67% on sample dataset (improve with more data)

## Error Handling

The app handles:
- Empty input validation
- API connection errors
- Invalid JSON responses
- Model loading failures
- CORS issues

## Deployment

### Backend Deployment (Heroku/Render)
1. Set up a Python web server
2. Install dependencies from `requirements.txt`
3. Ensure model files are included in deployment
4. Set environment variables as needed

### Frontend Deployment (Vercel/Netlify)
1. Build the React app: `npm run build`
2. Deploy the build folder
3. Set `REACT_APP_API_URL` environment variable

## Improvements

- **Better Dataset**: Use real spam/ham datasets
- **Model Tuning**: Hyperparameter optimization
- **More Features**: Email headers, sender analysis
- **Real-time Updates**: WebSocket integration
- **User Authentication**: Save classification history
- **Batch Processing**: Classify multiple emails

## Troubleshooting

**CORS Issues**: Ensure Flask-CORS is installed and enabled
**Model Loading**: Check that `spam_model.pkl` and `vectorizer.pkl` exist
**API Connection**: Verify backend is running on correct port
**Build Errors**: Ensure all dependencies are installed

## License

MIT License
