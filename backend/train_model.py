import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import re

# Sample spam dataset (you can replace this with a real dataset)
data = {
    'message': [
        # Spam messages
        'Congratulations! You have won a $1000 Walmart gift card. Click here to claim now.',
        'URGENT! Your account has been suspended. Please verify your details immediately.',
        'FREE entry into our contest! Win a brand new iPhone 15 Pro!',
        'Limited time offer! Get 90% off on all products. Shop now!',
        'You have been selected for a cash prize of $5000. Claim within 24 hours.',
        'Exclusive deal just for you! Save big on your next purchase.',
        'WINNER! You have won a luxury vacation package. Call now!',
        'Last chance! Buy now and get free shipping worldwide.',
        'Special promotion! Get a free trial of our premium service.',
        'Breaking news! You have been chosen for a secret shopper program.',
        
        # Not spam messages
        'Hey John, are we still meeting for lunch tomorrow at 12pm?',
        'The meeting has been rescheduled to 3 PM. Please update your calendar.',
        'Can you send me the project report by end of day?',
        'Thanks for your help with the presentation yesterday.',
        'Reminder: Your dentist appointment is scheduled for next Monday.',
        'I have attached the documents you requested for the review.',
        'Great job on the quarterly results! The team is impressed.',
        'Please find the invoice attached for last month\'s services.',
        'Looking forward to seeing you at the conference next week.',
        'The package has been shipped and will arrive in 2-3 business days.',
        
        # More spam
        'BREAKING: Your bank account is at risk. Click here to secure it now.',
        'FREE MONEY! Get $1000 cash in your account today. No strings attached.',
        'You have been pre-approved for a loan of $50,000. Apply now!',
        'Don\'t miss out! This offer expires tonight. Save 95%!',
        'Congratulations! You are our lucky winner. Claim your prize.',
        
        # More not spam
        'The weather is nice today. Would you like to go for a walk?',
        'I have finished the analysis and sent you the results.',
        'Can we schedule a call to discuss the new project requirements?',
        'Your order has been confirmed and will be delivered tomorrow.',
        'Thank you for your continued support of our organization.'
    ],
    'label': [
        # Spam labels (1)
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
        # Not spam labels (0)
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        # More spam
        1, 1, 1, 1, 1,
        # More not spam
        0, 0, 0, 0, 0
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Text preprocessing function
def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Preprocess messages
df['processed_message'] = df['message'].apply(preprocess_text)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    df['processed_message'], 
    df['label'], 
    test_size=0.2, 
    random_state=42
)

# Create TF-IDF Vectorizer
vectorizer = TfidfVectorizer(max_features=3000, stop_words='english')

# Fit and transform the training data
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Train Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# Make predictions
y_pred = model.predict(X_test_tfidf)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Not Spam', 'Spam']))

# Save the model and vectorizer
joblib.dump(model, 'spam_model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')

print("\nModel and vectorizer saved successfully!")
print(f"Model saved as: spam_model.pkl")
print(f"Vectorizer saved as: vectorizer.pkl")
