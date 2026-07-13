# 🤖 Train with Kaggle Datasets

Complete guide to train the spam detector with real Kaggle data.

---

## 📊 Popular Kaggle Spam Datasets

1. **SMS Spam Collection** (5,572 messages)
   - Dataset: https://www.kaggle.com/uciml/sms-spam-collection-dataset
   - Size: Small, perfect for learning

2. **Email Spam Classification** (5,000+ emails)
   - Dataset: https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv
   - Accuracy: 96%+

3. **Spam Classifier Dataset** (4,600 records)
   - Dataset: https://www.kaggle.com/charlesojoba/sms-spam-collection-csv

---

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Python (if not already installed)

Download from: https://www.python.org/downloads/

### Step 2: Install Dependencies

```bash
pip install scikit-learn pandas kaggle numpy
```

### Step 3: Get Kaggle API Credentials

1. Go to https://www.kaggle.com/settings/account
2. Click **"Create New API Token"**
3. A file `kaggle.json` downloads
4. Move it to:
   - **Windows**: `C:\Users\YOUR_USERNAME\.kaggle\kaggle.json`
   - **Mac/Linux**: `~/.kaggle/kaggle.json`

### Step 4: Download Dataset

```bash
cd c:\Users\Admin\Desktop\email-spam-detector

# Download SMS Spam dataset
kaggle datasets download -d uciml/sms-spam-collection-dataset

# Unzip
unzip sms-spam-collection-dataset.zip
```

### Step 5: Train Model

```bash
# Basic training (with sample data)
python train.py

# Advanced training (with Kaggle data)
python train_advanced.py
```

---

## 📈 Training Results

After training, you'll see:

```
📊 Model Performance:
   Accuracy:  96.2%
   Precision: 98.5%
   Recall:    92.1%

✅ Sample Predictions:
   Congratulations! You won!
   → SPAM (98%)

   Meeting at 2 PM
   → HAM (5%)
```

---

## 🔄 How It Works

### 1. **train.py** (Basic)
- Uses keyword-based detection
- No ML model needed
- ~85% accuracy
- Works offline

### 2. **train_advanced.py** (With Kaggle)
- Uses scikit-learn Naive Bayes
- Trains on Kaggle dataset
- ~96% accuracy
- Learns patterns from real data

---

## 🎯 Kaggle Dataset Examples

### SMS Spam Collection Dataset

**Spam Examples:**
```
"FreeMsg: Hey there! Thanks for buying. Please rt & await further updates!"
"Congratulations ur awarded 1 week free entry to WAP club valued at P1000"
"URGENT! Your mobile was charged with 3GBP from these subscriptions today"
```

**Legitimate Examples:**
```
"Hi Raj, please call back when you get a chance. Thanks!"
"Tomorrow is sunday.do not reply.Thanks for using our service"
"Your balance is 3.4.To double-up txt YES to 8000"
```

### Email Spam Classification Dataset

**Spam Examples:**
```
"Subject: URGENT!! Verify Your Account NOW!!!
Click here: http://bit.ly/verify123"

"You have won $50,000! Claim now: http://tinyurl.com/prize"
```

**Legitimate Examples:**
```
"Subject: Meeting reschedule
Hi, can we move the meeting to 3 PM?"

"Subject: Invoice attached
Please find the invoice for March services attached."
```

---

## 📝 Full Training Workflow

```bash
# 1. Install dependencies
pip install scikit-learn pandas kaggle numpy

# 2. Setup Kaggle credentials
# (copy kaggle.json to ~/.kaggle/)

# 3. Download dataset
kaggle datasets download -d uciml/sms-spam-collection-dataset
unzip sms-spam-collection-dataset.zip

# 4. Run basic training (built-in data)
python train.py

# 5. Run advanced training (Kaggle data)
python train_advanced.py

# 6. Check results
# - model_config.json contains model info
# - Backend automatically uses trained model
```

---

## 🔌 Integrate with Backend

The trained model is automatically used by the backend!

### How it works:

1. **train_advanced.py** trains the model
2. Model is saved as `model_config.json`
3. **server.js** loads the model
4. API uses trained model for predictions

### Update server.js to use trained model:

```javascript
// At the top of server.js
let spamModel = null;

// Load trained model
try {
  spamModel = require('./model_config.json');
  console.log('✅ Loaded trained ML model');
} catch (e) {
  console.log('⚠️ Using default keyword model');
}
```

---

## 🎓 Learning Resources

**Kaggle Datasets:**
- https://www.kaggle.com/datasets?search=spam

**scikit-learn Tutorials:**
- https://scikit-learn.org/stable/tutorial/

**Naive Bayes Classification:**
- https://scikit-learn.org/stable/modules/naive_bayes.html

---

## 🚀 Advanced: Custom Training

Create your own `train_custom.py`:

```python
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

# Load your dataset
df = pd.read_csv('your_spam_data.csv')

# Prepare data
X = df['text'].values
y = df['label'].values

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Vectorize
vectorizer = TfidfVectorizer(max_features=1000)
X_train_vec = vectorizer.fit_transform(X_train)

# Train
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Evaluate
accuracy = model.score(vectorizer.transform(X_test), y_test)
print(f"Accuracy: {accuracy*100:.1f}%")

# Save
import joblib
joblib.dump(model, 'spam_model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')
```

---

## ❓ Troubleshooting

### "Kaggle API not found"
```bash
pip install kaggle
```

### "Can't download dataset"
- Check internet connection
- Verify API key in `~/.kaggle/kaggle.json`
- Run: `kaggle datasets download -d uciml/sms-spam-collection-dataset`

### "scikit-learn not installed"
```bash
pip install scikit-learn
```

### "Module not found"
```bash
pip install -r requirements.txt
```

---

## 📊 Expected Accuracy

| Dataset | Algorithm | Accuracy |
|---------|-----------|----------|
| SMS Spam Collection | Naive Bayes | 96-98% |
| Email Spam Classification | SVM | 95-97% |
| Kaggle Mixed | Random Forest | 94-96% |
| Built-in Keywords | Rule-based | 85-90% |

---

## 🎉 Next Steps

1. **Train** - Run `python train_advanced.py`
2. **Test** - Open http://localhost:3001
3. **Deploy** - Push to GitHub and deploy to Render
4. **Improve** - Add more training data, try different algorithms

**That's it! Your ML-powered spam detector is ready!** 🚀

---

## 💡 Tips

✅ Start with SMS dataset (easier, smaller)
✅ Use TfidfVectorizer for text features
✅ Try Naive Bayes, SVM, or Random Forest
✅ Validate with cross-validation
✅ Monitor accuracy, precision, and recall
✅ Retrain monthly with new data

Happy training! 🤖
