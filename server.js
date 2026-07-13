const express = require('express');
const cors = require('cors');
const path = require('path');

const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static(__dirname));

// Spam keywords and patterns
const SPAM_KEYWORDS = [
  'winner', 'congratulations', 'claim', 'urgent', 'act now',
  'limited time', 'free money', 'click here', 'verify account',
  'confirm identity', 'update payment', 'suspicious', 'unusual activity',
  'bitcoin', 'crypto', 'forex', 'loan', 'nigerian prince',
  'viagra', 'casino', 'lottery', 'pharmacy', 'weight loss',
  'click bait', 'unsubscribe', 'dear sir', 'dear madam',
  'dear customer', 'dear user', 're-activate', 'reactivate'
];

function detectSpam(email, subject, body) {
  let spamScore = 0;
  const detectedSpamWords = [];

  const text = `${email} ${subject} ${body}`.toLowerCase();

  // Check for spam keywords
  SPAM_KEYWORDS.forEach(keyword => {
    if (text.includes(keyword)) {
      spamScore += 10;
      detectedSpamWords.push(keyword);
    }
  });

  // Check for multiple exclamation marks
  if ((body.match(/!/g) || []).length > 3) {
    spamScore += 15;
    detectedSpamWords.push('multiple exclamation marks');
  }

  // Check for ALL CAPS
  const capsLetters = (body.match(/[A-Z]/g) || []).length;
  const totalLetters = (body.match(/[a-zA-Z]/g) || []).length;
  if (totalLetters > 0 && capsLetters / totalLetters > 0.5) {
    spamScore += 20;
    detectedSpamWords.push('excessive uppercase');
  }

  // Check for suspicious links
  if (text.match(/bit\.ly|tinyurl|short\.link/gi)) {
    spamScore += 25;
    detectedSpamWords.push('shortened URL');
  }

  // Check for email spoofing attempts
  if (text.includes('from:') && text.includes('@') && email !== text.split('from:')[1].split(' ')[0]) {
    spamScore += 15;
    detectedSpamWords.push('email spoofing');
  }

  // Check for numbers instead of letters
  if (text.match(/0|1|3|4|5|7|8|9/g) && text.match(/0/g).length > 3) {
    spamScore += 10;
    detectedSpamWords.push('number substitution');
  }

  return {
    spamScore: Math.min(spamScore, 100),
    isSpam: spamScore >= 40,
    reasons: [...new Set(detectedSpamWords)],
    confidence: Math.min(spamScore, 100)
  };
}

// API Endpoint
app.post('/api/check-spam', (req, res) => {
  const { email, subject, body } = req.body;

  if (!email || !subject || !body) {
    return res.status(400).json({
      error: 'Email, subject, and body are required'
    });
  }

  const result = detectSpam(email, subject, body);

  res.json({
    success: true,
    email,
    subject,
    result
  });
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
