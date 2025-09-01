# Quick Setup Guide

## ✅ Project Structure Created

```
venther-workpad/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI webhook
│   ├── handlers.py      # Message processing
│   ├── chains.py        # LangChain LLMs
│   ├── whatsapp.py      # WhatsApp API
│   ├── sheets.py        # Google Sheets
│   ├── utils.py         # Utilities
│   └── invoice.py       # PDF generation
├── sample_data/
│   ├── products.json    # Sample products
│   └── policies.json    # Business policies
├── requirements.txt     # Dependencies
├── env.example          # Environment template
└── README.md           # Full documentation
```

## 🚀 Next Steps

### 1. Setup Python Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
# Copy and edit environment file
copy env.example .env
```

**Required in .env:**
- `OPENAI_API_KEY=sk-your-key-here`
- `WA_PHONE_NUMBER_ID=your-phone-id`
- `WA_TOKEN=your-whatsapp-token`
- `WA_VERIFY_TOKEN=any-secret-string`

### 3. Start Server
```bash
uvicorn app.main:app --reload --port 8000
```

## 📱 WhatsApp Setup

1. Go to [Meta Developers](https://developers.facebook.com/)
2. Create WhatsApp Business App
3. Set webhook URL: `https://your-domain.com/webhook`
4. Set verify token to match `WA_VERIFY_TOKEN`

## 🧪 Test Locally

Use ngrok for local testing:
```bash
ngrok http 8000
```

Then use the ngrok URL as your webhook endpoint.

## 📊 Optional: Google Sheets

1. Create Google Cloud project
2. Enable Sheets API
3. Create service account
4. Download `gcp-service-account.json`
5. Create sheet with tabs: Products, Policies, Orders

## 🎯 Ready to Use!

The agent supports:
- Price queries: "What's the price of Black Abaya M?"
- Order creation: "I want to order Black Abaya M qty 2"
- Policy info: "What's your return policy?"
- Bilingual: English ↔ Urdu
