# Email Spam Detector 📧

A simple, lightweight email spam detection system with a beautiful web interface.

## Features

✅ Detects spam emails instantly
✅ Analyzes email content for spam keywords
✅ Beautiful, responsive UI
✅ Zero database needed
✅ Super fast and simple

## Quick Start (Local)

### 1. Install Dependencies
```bash
npm install
```

### 2. Start Server
```bash
npm start
```

Server runs on `http://localhost:3001`

### 3. Open Frontend
```bash
# Open index.html in browser
open index.html
# or just double-click index.html
```

### 4. Test It

**Example Spam Email:**
- Email: `noreply@suspicious.com`
- Subject: `🎉 YOU WON $1,000,000!!!`
- Body: `Congratulations! Click here to claim your prize. Act now! Limited time offer!!!`

**Example Legitimate Email:**
- Email: `john@google.com`
- Subject: `Meeting rescheduled to 3 PM`
- Body: `Hi, the meeting is rescheduled to 3 PM tomorrow. See you then.`

---

## Deploy to Free Platforms

### Option 1: Render (Backend) + GitHub Pages (Frontend)

**Backend on Render:**
1. Push to GitHub
2. Go to https://render.com
3. Create new Web Service
4. Select your repo
5. Build Command: `npm install`
6. Start Command: `npm start`
7. Deploy!

**Frontend on GitHub Pages:**
1. Create `docs` folder
2. Copy `index.html` into `docs`
3. Update API URL in HTML: `https://your-render-backend.onrender.com`
4. Push to GitHub
5. Enable GitHub Pages (Settings → Pages → `docs` folder)

---

## How Spam Detection Works

The system checks for:

✅ **Spam Keywords** (40+ keywords like "winner", "congratulations", "urgent")
✅ **Excessive Punctuation** (multiple exclamation marks)
✅ **ALL CAPS TEXT** (more than 50% uppercase)
✅ **Shortened URLs** (bit.ly, tinyurl, etc.)
✅ **Email Spoofing** (mismatched sender addresses)
✅ **Number Substitution** (replacing letters with numbers)

Each indicator adds points to spam score (0-100).
- Score < 40 = Legitimate
- Score ≥ 40 = Likely Spam

---

## File Structure

```
email-spam-detector/
├── package.json       (Dependencies)
├── server.js          (Backend API)
├── index.html         (Frontend UI)
└── README.md          (This file)
```

That's it! 🎉

---

## API

### Check Spam Endpoint

**POST** `/api/check-spam`

**Request:**
```json
{
  "email": "sender@example.com",
  "subject": "Email subject",
  "body": "Email content..."
}
```

**Response:**
```json
{
  "success": true,
  "email": "sender@example.com",
  "result": {
    "spamScore": 45,
    "isSpam": true,
    "reasons": ["winner", "multiple exclamation marks"],
    "confidence": 45
  }
}
```

---

## Tech Stack

- **Backend**: Node.js + Express (no database)
- **Frontend**: Pure HTML + CSS + JavaScript (no build tool)
- **Deployment**: Render + GitHub Pages (both free)

---

## Performance

- Response time: < 100ms
- No database needed
- 0 external dependencies in frontend
- Mobile optimized

---

## License

MIT - Free to use and modify

---

## Notes

- No email is actually sent or stored
- All processing happens in real-time
- Results are not saved
- Perfect for learning or production use

Enjoy! 🎉
