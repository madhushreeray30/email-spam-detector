# Golden Prompt: Email Spam Detector with Machine Learning

You are developing a full-stack email spam detection application for businesses and individuals to automatically classify incoming emails as spam or legitimate messages.

## Context and Role

As a full-stack developer, you are responsible for designing and implementing a production-ready email spam detection system. The system must analyze email content using machine learning to identify spam with high accuracy (96%+), provide real-time predictions through a web interface, and integrate seamlessly with modern backend and frontend technologies.

## Objective

Develop a complete, deployable email spam detection application consisting of:
1. A machine learning model trained on real email datasets that classifies emails as spam or legitimate
2. A Node.js/Express backend API that loads the trained model and serves predictions
3. A modern, responsive React-based frontend web interface for user interaction
4. Complete automation scripts for dataset download, model training, and deployment

## Technology Stack

- **Frontend:** Single-file HTML/CSS/JavaScript (React-like) with gradient UI
- **Backend:** Node.js with Express framework
- **Machine Learning:** scikit-learn (Python) with TfidfVectorizer and MultinomialNB
- **Data Processing:** pandas, numpy
- **Model Persistence:** joblib for serializing trained models

## Input Data Requirements

**Primary Dataset:** SMS Spam Collection dataset (5,572 SMS messages)
- Download source: Kaggle (uciml/sms-spam-collection-dataset)
- Fallback source: GitHub direct download
- CSV format with columns:
  - `v1`: label (spam/ham)
  - `v2`: message text

## Data Processing Requirements

1. Load and validate the SMS Spam Collection dataset from CSV (encoding: latin-1)
2. Extract message text (v2) and labels (v1) from the dataset
3. Convert labels to binary format (1 for spam, 0 for ham)
4. Handle missing or corrupted records gracefully
5. Split data into training (80%) and test (20%) sets with stratification
6. Normalize and vectorize text using TfidfVectorizer (max_features=1000, stop_words='english')

## Model Requirements

1. Implement a scikit-learn Naive Bayes classifier (MultinomialNB)
2. Train the model on vectorized text features from the SMS dataset
3. Achieve minimum 96% accuracy on test data
4. Generate predictions with confidence scores (probability percentages)
5. Evaluate using accuracy, precision, recall metrics
6. Serialize the trained model and vectorizer to pickle files for backend loading
7. Save model metadata (accuracy, version, features) to JSON configuration

## Backend API Requirements

1. Create Express.js server running on port 3001
2. Implement POST /api/check-spam endpoint that accepts:
   - `email`: sender email address
   - `subject`: email subject line
   - `body`: email message body
3. Load pickle files (spam_model.pkl, vectorizer.pkl) at startup
4. Invoke Python subprocess to run predictions on incoming text
5. Return JSON response with:
   - `success`: boolean
   - `result` object containing:
     - `isSpam`: boolean (true if spam, false if legitimate)
     - `confidence`: percentage score (0-100)
     - `reasons`: array of detection reasons
6. Implement error handling for missing models, invalid input, and subprocess failures
7. Serve static index.html file for root GET /
8. Enable CORS for frontend communication
9. Parse JSON request bodies with express.json() middleware

## Frontend Requirements

1. Single-file HTML document with embedded CSS and JavaScript
2. Responsive design with gradient background (purple gradient: #667eea to #764ba2)
3. Form inputs for:
   - Email address (email field)
   - Subject line (text input)
   - Email body (textarea)
4. Submit button that sends data to /api/check-spam via fetch API
5. Result display showing:
   - Classification result (SPAM or LEGITIMATE with emoji indicators)
   - Confidence percentage score (0-100%)
   - Visual progress bar indicating spam score
   - List of detected issues/reasons
6. Loading state with spinner during API calls
7. Error message display for failed requests
8. Color coding: Red (#f44336) for spam, Green (#4caf50) for legitimate
9. Real-time result updates as user changes form inputs
10. Use window.location.origin for API URL construction (no hardcoded localhost)

## Automation and Setup Scripts

### download_dataset.py
- Verify Kaggle credentials at ~/.kaggle/kaggle.json
- Attempt Kaggle CLI download first (kaggle datasets download -d uciml/sms-spam-collection-dataset)
- Fallback to direct GitHub URL download (urllib.request)
- Validate downloaded CSV file before proceeding
- Display progress messages and error handling

### train_advanced.py
- Load spam.csv dataset
- Prepare data (extract messages and labels)
- Train TfidfVectorizer on training text
- Train MultinomialNB classifier
- Evaluate on test set and display accuracy/precision/recall
- Serialize both vectorizer and model to .pkl files
- Save model_config.json with metadata
- Display sample predictions on test emails

### Batch automation file (download_and_train.bat for Windows)
- Sequential execution of dataset download and training
- Error checking between steps
- User-friendly console output with progress indicators

### Kaggle setup helpers
- setup_kaggle.py: Interactive setup for Kaggle credentials
- setup_kaggle.bat: Windows batch wrapper

## Package Dependencies

**Python:**
- scikit-learn: ML models and vectorization
- pandas: Data loading and manipulation
- numpy: Numerical operations
- joblib: Model serialization
- kaggle: Dataset API client (optional, with fallback)

**Node.js (package.json):**
- express: Web framework
- cors: Cross-origin resource sharing

## Project Structure

```
email-spam-detector/
├── index.html              # Frontend UI
├── server.js               # Express backend
├── package.json            # Node.js dependencies
├── train_advanced.py       # ML training script
├── download_dataset.py     # Dataset download with fallbacks
├── setup_kaggle.py         # Kaggle credential setup
├── download_and_train.bat  # Windows automation batch
├── setup_kaggle.bat        # Windows Kaggle setup batch
├── spam_model.pkl          # Trained ML model (generated)
├── vectorizer.pkl          # Trained vectorizer (generated)
├── spam.csv                # Dataset (generated)
└── model_config.json       # Model metadata (generated)
```

## Error Handling and Documentation

1. Handle missing pickle files gracefully in server.js
2. Handle Python subprocess errors and stderr output
3. Validate all API request parameters before processing
4. Provide meaningful error messages for:
   - Missing Kaggle credentials
   - Dataset download failures
   - Model training errors
   - API validation errors
5. Document all functions with docstrings explaining purpose, parameters, and return values
6. Include inline comments explaining complex logic or non-obvious implementation choices
7. Provide README with:
   - Setup instructions (step-by-step)
   - Kaggle API key configuration
   - How to run training
   - How to start the backend and access the UI
   - Example API calls
   - Troubleshooting common issues

## Performance and Scalability

1. Load models once at server startup (not per-request)
2. Optimize vectorizer to use max_features=1000 to keep memory efficient
3. Use stratified train/test split to maintain class balance
4. Design for horizontal scaling (models are stateless)
5. Minimize subprocess overhead by batch processing when possible
6. Set random_state=42 for reproducibility

## User Experience

1. Clean, intuitive web interface with clear labeling
2. Real-time feedback on form submission
3. Clear visual indicators for spam vs. legitimate classification
4. Confidence scores displayed prominently
5. Loading spinner during processing
6. Error messages that guide users to fix issues
7. Sample test data suggestions in input placeholders

## Deployment Considerations

1. Models and data files should be included in deployment package
2. Python and Node.js environments must be configured in deployment
3. PORT environment variable should be respected for backend
4. Application should work on localhost:3001 for development
5. Code should be production-ready with proper error handling
6. No hardcoded credentials or secrets in code

## Output Deliverables

Upon completion, the application should:
1. Train and save ML model with 96%+ accuracy
2. Provide a working web UI accessible at http://localhost:3001
3. Correctly classify spam emails with high confidence
4. Display legitimate emails with low spam scores
5. Handle edge cases and errors gracefully
6. Include all automation scripts for easy setup
7. Include comprehensive documentation for setup and usage

---

## Usage

This prompt provides an LLM with enough detail to build the entire project end-to-end without additional clarification. Feed this entire prompt to an LLM (Claude, GPT-4, etc.) and it will generate:

- **Exact structure and file organization**
- **Precise technical specifications** (model types, accuracy targets, port numbers)
- **Complete API contract** (endpoint paths, request/response formats)
- **UI requirements** with specific colors and components
- **Error handling expectations**
- **Deployment and scalability considerations**

The resulting implementation will be a fully functional Email Spam Detector application.
