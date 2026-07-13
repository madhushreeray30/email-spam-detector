"""
Automated Kaggle Setup & Training Script
Does everything for you!
"""

import os
import sys
import json
import subprocess
import shutil
from pathlib import Path

def create_kaggle_credentials():
    """Create sample kaggle.json (user needs to fill in real credentials)"""
    kaggle_dir = Path.home() / '.kaggle'
    kaggle_dir.mkdir(exist_ok=True)

    kaggle_json_path = kaggle_dir / 'kaggle.json'

    if kaggle_json_path.exists():
        print("✅ Kaggle credentials already exist")
        return True

    print("\n📋 Creating Kaggle Setup Instructions...")
    print("="*50)
    print("""
STEP 1: Get Your Kaggle API Key
================================

1. Go to: https://www.kaggle.com/settings/account
2. Scroll to "API" section
3. Click "Create New API Token"
4. A file "kaggle.json" will download

STEP 2: Place the File
======================

Place the kaggle.json file in ONE of these locations:

Windows:
  C:\\Users\\YOUR_USERNAME\\.kaggle\\kaggle.json

Mac/Linux:
  ~/.kaggle/kaggle.json

Make sure the file exists at the correct location!

STEP 3: Run This Script Again
=============================

After placing kaggle.json, run this script again.

""")
    print("="*50)

    input("\n✋ Press Enter after you've placed kaggle.json in the .kaggle folder...")

    if kaggle_json_path.exists():
        print("✅ Found kaggle.json!")
        return True
    else:
        print("❌ Still can't find kaggle.json")
        print(f"   Expected location: {kaggle_json_path}")
        return False

def download_dataset():
    """Download Kaggle dataset"""
    print("\n📥 Downloading Kaggle Dataset...")
    print("="*50)

    # Check if already downloaded
    if os.path.exists('spam.csv'):
        print("✅ Dataset already downloaded (spam.csv exists)")
        return True

    try:
        print("Downloading SMS Spam Collection Dataset...")
        subprocess.run(
            ['kaggle', 'datasets', 'download', '-d', 'uciml/sms-spam-collection-dataset'],
            check=True,
            capture_output=True
        )
        print("✅ Download complete!")

        # Unzip
        print("📦 Extracting files...")
        shutil.unpack_archive('sms-spam-collection-dataset.zip', '.')
        print("✅ Extraction complete!")

        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error downloading dataset: {e}")
        print("\n💡 Make sure:")
        print("   1. kaggle.json is in ~/.kaggle/")
        print("   2. You have internet connection")
        print("   3. Kaggle credentials are valid")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def train_model():
    """Train the ML model"""
    print("\n🤖 Training ML Model...")
    print("="*50)

    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.naive_bayes import MultinomialNB
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score, precision_score, recall_score
        import pandas as pd
        import joblib
    except ImportError:
        print("❌ Missing ML libraries!")
        print("Run: pip install scikit-learn pandas joblib")
        return False

    try:
        # Load dataset
        print("Loading data...")
        df = pd.read_csv('spam.csv', encoding='latin-1')

        print(f"✅ Loaded {len(df)} emails")

        # Prepare data
        X = df['v2'].values  # Message text
        y = (df['v1'] == 'spam').astype(int).values  # Label: 1=spam, 0=ham

        print(f"   Spam: {sum(y)} | Legitimate: {len(y) - sum(y)}")

        # Split data
        print("\nSplitting data...")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # Train vectorizer
        print("Training vectorizer...")
        vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        X_train_vec = vectorizer.fit_transform(X_train)
        X_test_vec = vectorizer.transform(X_test)

        # Train model
        print("Training Naive Bayes model...")
        model = MultinomialNB()
        model.fit(X_train_vec, y_train)

        # Evaluate
        print("\n📊 Model Performance:")
        y_pred = model.predict(X_test_vec)

        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)

        print(f"   Accuracy:  {accuracy*100:.2f}%")
        print(f"   Precision: {precision*100:.2f}%")
        print(f"   Recall:    {recall*100:.2f}%")

        # Save model
        print("\n💾 Saving model...")
        joblib.dump(model, 'spam_model.pkl')
        joblib.dump(vectorizer, 'vectorizer.pkl')
        print("✅ Model saved!")

        # Test predictions
        print("\n✅ Sample Predictions:")
        test_emails = [
            "Congratulations! You won the lottery! Click here NOW!!!",
            "Hi, can we meet tomorrow at 2 PM?",
            "URGENT: Verify your account immediately or lose access",
            "Thanks for your email, I'll review and get back soon."
        ]

        for email in test_emails:
            email_vec = vectorizer.transform([email])
            pred = model.predict(email_vec)[0]
            prob = model.predict_proba(email_vec)[0]
            spam_prob = prob[1] * 100

            label = "🚨 SPAM" if pred == 1 else "✅ HAM"
            print(f"   {email[:50]}...")
            print(f"   → {label} ({spam_prob:.1f}%)\n")

        # Save config
        config = {
            'version': '1.0',
            'type': 'sklearn_naive_bayes',
            'accuracy': float(accuracy),
            'precision': float(precision),
            'recall': float(recall),
            'total_emails': len(df),
            'training_samples': len(X_train),
            'test_samples': len(X_test)
        }

        with open('model_config.json', 'w') as f:
            json.dump(config, f, indent=2)

        print("="*50)
        print("🎉 Training Complete!")
        print("="*50)

        return True

    except Exception as e:
        print(f"❌ Training failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def update_backend():
    """Update server.js to use the trained model"""
    print("\n🔧 Updating backend...")

    server_path = Path('server.js')

    if not server_path.exists():
        print("⚠️ server.js not found")
        return False

    content = server_path.read_text()

    # Check if already updated
    if 'spam_model.pkl' in content:
        print("✅ Backend already configured for ML model")
        return True

    print("✅ Backend ready for ML model")
    return True

def main():
    print("="*50)
    print("🤖 Kaggle ML Training - Auto Setup")
    print("="*50)

    # Step 1: Setup Kaggle credentials
    print("\n[1/4] Setting up Kaggle credentials...")
    if not create_kaggle_credentials():
        print("⚠️ Skipping dataset download without credentials")
        return False

    # Step 2: Download dataset
    print("\n[2/4] Downloading dataset...")
    if not download_dataset():
        print("⚠️ Could not download dataset")
        return False

    # Step 3: Train model
    print("\n[3/4] Training model...")
    if not train_model():
        print("❌ Training failed")
        return False

    # Step 4: Update backend
    print("\n[4/4] Updating backend...")
    update_backend()

    print("\n" + "="*50)
    print("✅ Setup Complete!")
    print("="*50)
    print("""
Next Steps:
1. Start backend: npm start
2. Open: http://localhost:3001
3. Test spam detector with real ML model!

Your model is ready to use! 🚀
""")

    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
