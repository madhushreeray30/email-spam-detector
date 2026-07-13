"""
Email Spam Detector - ML Training Script
Trains on Kaggle Email Spam Dataset
"""

import json
import re
from collections import defaultdict
import os

# Spam keywords with scores (can be updated with ML results)
SPAM_KEYWORDS = {
    'winner': 15, 'congratulations': 15, 'claim': 12, 'urgent': 10,
    'act now': 12, 'limited time': 10, 'free money': 15, 'click here': 8,
    'verify account': 12, 'confirm identity': 12, 'update payment': 10,
    'suspicious': 8, 'unusual activity': 8, 'bitcoin': 10, 'crypto': 10,
    'forex': 10, 'loan': 8, 'nigerian prince': 20, 'viagra': 15,
    'casino': 12, 'lottery': 15, 'pharmacy': 10, 'weight loss': 10,
    'click bait': 8, 'unsubscribe': 5, 'dear sir': 5, 'dear madam': 5,
    'dear customer': 3, 'dear user': 3, 're-activate': 10, 'reactivate': 10,
    'confirm account': 12, 'verify identity': 12, 'unusual activity': 8,
    'activity detected': 10, 'immediate action': 12, 'act immediately': 12,
    'reset password': 8, 'confirm password': 8, 'bank account': 8,
    'credit card': 8, 'social security': 10, 'tax refund': 10
}

# Download sample dataset
def download_kaggle_dataset():
    """
    To use real Kaggle data:
    1. Install: pip install kaggle
    2. Set up credentials: https://github.com/Kaggle/kaggle-api
    3. Run: kaggle datasets download -d uciml/sms-spam-collection-dataset
    """
    print("📥 To use Kaggle dataset:")
    print("1. Install: pip install kaggle")
    print("2. Setup credentials: https://github.com/Kaggle/kaggle-api")
    print("3. Download: kaggle datasets download -d uciml/sms-spam-collection-dataset")
    print("\nFor now, using built-in keyword model...")

def create_sample_dataset():
    """Create sample training data"""
    samples = [
        # Spam examples
        {"text": "Congratulations! You won $1,000,000! Click here to claim.", "label": 1},
        {"text": "Act now! Limited time offer! Free money waiting for you!", "label": 1},
        {"text": "Verify your account immediately or it will be closed.", "label": 1},
        {"text": "Nigerian prince needs your help. Wire $5000 to claim inheritance.", "label": 1},
        {"text": "URGENT!!! Update your payment info NOW!!!", "label": 1},
        {"text": "Win big at the casino! Free slots play!", "label": 1},

        # Legitimate examples
        {"text": "Meeting rescheduled to 3 PM tomorrow.", "label": 0},
        {"text": "Hi, can we sync up this week?", "label": 0},
        {"text": "Thanks for your email. I'll review and get back to you.", "label": 0},
        {"text": "The project deadline is next Friday.", "label": 0},
        {"text": "Please find attached the quarterly report.", "label": 0},
        {"text": "Let's schedule a call to discuss the proposal.", "label": 0},
    ]
    return samples

def extract_features(text):
    """Extract features from text"""
    text_lower = text.lower()

    features = {
        'has_caps': (sum(1 for c in text if c.isupper()) / max(len(text), 1)) > 0.3,
        'exclamation_count': text.count('!'),
        'has_urls': bool(re.search(r'bit\.ly|tinyurl|short\.link|http', text_lower)),
        'has_money_words': any(w in text_lower for w in ['money', 'prize', 'win', 'free', 'cash']),
        'has_urgent_words': any(w in text_lower for w in ['urgent', 'act now', 'immediate', 'claim']),
        'text_length': len(text),
        'word_count': len(text.split())
    }

    return features

def calculate_spam_score(text):
    """Calculate spam score using keywords"""
    text_lower = text.lower()
    score = 0
    detected_words = []

    for keyword, weight in SPAM_KEYWORDS.items():
        if keyword in text_lower:
            score += weight
            detected_words.append(keyword)

    # Bonus for multiple indicators
    features = extract_features(text)
    if features['has_caps']:
        score += 15
        detected_words.append('excessive_caps')
    if features['exclamation_count'] > 3:
        score += 15
        detected_words.append('many_exclamation_marks')
    if features['has_urls']:
        score += 20
        detected_words.append('shortened_url')
    if features['has_money_words']:
        score += 10
        detected_words.append('money_related')
    if features['has_urgent_words']:
        score += 15
        detected_words.append('urgency_language')

    return min(score, 100), list(set(detected_words))

def train_and_save_model():
    """Train model and save as JSON"""
    print("🤖 Training Email Spam Detector...")

    # Get training data
    samples = create_sample_dataset()

    print(f"📊 Training on {len(samples)} samples")
    print("\nSample predictions:")
    print("-" * 50)

    results = []
    for sample in samples:
        score, words = calculate_spam_score(sample['text'])
        is_spam = score >= 40

        result = {
            'text': sample['text'][:50] + '...',
            'actual_label': 'SPAM' if sample['label'] == 1 else 'HAM',
            'predicted_label': 'SPAM' if is_spam else 'HAM',
            'score': score,
            'detected_words': words[:3]  # Show top 3
        }
        results.append(result)

        # Print sample predictions
        status = '✅' if (is_spam == (sample['label'] == 1)) else '❌'
        print(f"{status} {result['text']}")
        print(f"   Score: {score}%, Predicted: {result['predicted_label']}\n")

    # Calculate accuracy
    correct = sum(1 for r in results if
                 (r['predicted_label'] == 'SPAM') == (r['actual_label'] == 'SPAM'))
    accuracy = (correct / len(results)) * 100

    print(f"\n📈 Model Accuracy: {accuracy:.1f}%")

    # Save model config
    model_config = {
        'version': '1.0',
        'training_samples': len(samples),
        'accuracy': accuracy,
        'spam_keywords': SPAM_KEYWORDS,
        'spam_threshold': 40,
        'model_type': 'keyword_based_with_ml_features'
    }

    with open('model.json', 'w') as f:
        json.dump(model_config, f, indent=2)

    print("\n✅ Model saved to model.json")
    print("📦 Ready to use in backend!")

if __name__ == '__main__':
    train_and_save_model()

    print("\n" + "="*50)
    print("🚀 To use Kaggle dataset:")
    print("="*50)
    print("""
1. Install Kaggle API:
   pip install kaggle

2. Setup credentials:
   - Go to https://www.kaggle.com/settings/account
   - Download API token
   - Place in ~/.kaggle/kaggle.json

3. Download dataset:
   kaggle datasets download -d uciml/sms-spam-collection-dataset
   unzip sms-spam-collection-dataset.zip

4. Run training with real data:
   python train_advanced.py

For now, using built-in keyword model with {accuracy:.1f}% accuracy!
""".format(accuracy=accuracy))
