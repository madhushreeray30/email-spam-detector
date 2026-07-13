const express = require('express');
const cors = require('cors');
const path = require('path');
const { spawn } = require('child_process');
const fs = require('fs');

const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static(__dirname));

let mlModel = null;

function predictWithML(text) {
  return new Promise((resolve) => {
    const scriptDir = __dirname;
    const pythonScript = `
import joblib
import os
os.chdir('${scriptDir.replace(/\\/g, '\\\\')}')
model = joblib.load('spam_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')
text_vec = vectorizer.transform(['${text.replace(/'/g, "\\'")}'])
pred = model.predict(text_vec)[0]
prob = model.predict_proba(text_vec)[0]
spam_prob = prob[1] * 100 if len(prob) > 1 else 0
print(f'{pred},{spam_prob:.2f}')
`;

    const pythonProcess = spawn('python', ['-c', pythonScript], {
      cwd: scriptDir
    });

    let output = '';
    let errorOutput = '';

    pythonProcess.stdout.on('data', (data) => {
      output += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
      errorOutput += data.toString();
    });

    pythonProcess.on('close', (code) => {
      if (code === 0 && output.trim()) {
        try {
          const [pred, prob] = output.trim().split(',');
          resolve({
            isSpam: pred === '1',
            confidence: parseFloat(prob)
          });
        } catch (e) {
          console.error('Parse error:', e, 'Output:', output);
          resolve({ isSpam: false, confidence: 0 });
        }
      } else {
        if (errorOutput) console.error('Python error:', errorOutput);
        resolve({ isSpam: false, confidence: 0 });
      }
    });

    pythonProcess.on('error', (err) => {
      console.error('Process error:', err);
      resolve({ isSpam: false, confidence: 0 });
    });
  });
}

function detectSpam(email, subject, body) {
  const text = `${subject} ${body}`.toLowerCase();
  return predictWithML(text);
}

// API Endpoint
app.post('/api/check-spam', async (req, res) => {
  try {
    const { email, subject, body } = req.body;

    if (!email || !subject || !body) {
      return res.status(400).json({
        error: 'Email, subject, and body are required'
      });
    }

    const result = await detectSpam(email, subject, body);

    res.json({
      success: true,
      email,
      subject,
      result: {
        isSpam: result.isSpam,
        confidence: result.confidence,
        spamScore: result.confidence,
        reasons: result.isSpam ? ['ML model detected spam patterns'] : ['Email appears legitimate']
      }
    });
  } catch (error) {
    console.error('Error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/health', (req, res) => {
  res.json({ status: 'OK' });
});

// Serve index.html for root path
app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'index.html'));
});

const PORT = process.env.PORT || 3001;
app.listen(PORT, () => {
  console.log(`✅ Spam Detector running on http://localhost:${PORT}`);
  console.log(`📧 Open your browser and go to http://localhost:${PORT}`);
});
