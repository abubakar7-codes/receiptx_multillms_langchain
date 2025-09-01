# Advanced Multi-LLM WhatsApp Agent 🚀

A sophisticated WhatsApp business agent built with LangChain, featuring **advanced multi-LLM architecture** with load balancing, conversation memory, and comprehensive monitoring.

## 🌟 Advanced Features

- 🧠 **Multi-LLM Architecture**: OpenAI GPT-4, Anthropic Claude, Google Gemini, Ollama (local)
- ⚡ **Intelligent Load Balancing**: Task-specific LLM selection with automatic fallbacks
- 🧭 **Conversation Memory**: Context-aware conversations with session management
- 📊 **Advanced Monitoring**: Real-time metrics, performance analytics, and error tracking
- 🛡️ **Fault Tolerance**: Automatic provider failover and error recovery
- 📱 **WhatsApp Integration**: Meta WhatsApp Business API
- 🛒 **E-commerce Functions**: Price queries, order creation, policy info
- 🌐 **Bilingual Support**: English ↔ Urdu translation with provider selection
- 📊 **Data Management**: Google Sheets integration + local JSON fallback
- 🛡️ **Policy Guard**: AI-powered compliance checking
- 📄 **Invoice Generation**: PDF invoice creation
- 🧪 **Comprehensive Testing**: Unit, integration, and end-to-end tests

## Quick Start

### 1. Setup Environment

```bash
# Create virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy `env.example` to `.env` and fill in your API keys:

```bash
cp env.example .env
```

Required variables:
- `OPENAI_API_KEY`: Your OpenAI API key
- `WA_PHONE_NUMBER_ID`: WhatsApp Business phone number ID
- `WA_TOKEN`: WhatsApp Business access token
- `WA_VERIFY_TOKEN`: Any secret string for webhook verification

Optional:
- `GOOGLE_API_KEY`: For Gemini translation
- `OLLAMA_BASE_URL`: For local Ollama translation
- `SHEETS_SPREADSHEET_ID`: Google Sheets integration

### 3. Run the Application

```bash
uvicorn app.main:app --reload --port 8000
```

The webhook will be available at: `http://localhost:8000/webhook`

## WhatsApp Setup

1. Create a Meta Developer account
2. Set up WhatsApp Business API
3. Configure webhook URL: `https://your-domain.com/webhook`
4. Set verify token to match `WA_VERIFY_TOKEN` in `.env`

## Google Sheets Integration (Optional)

1. Create a Google Cloud project
2. Enable Google Sheets API
3. Create a service account and download JSON credentials
4. Place `gcp-service-account.json` in project root
5. Create a Google Sheet with tabs: `Products`, `Policies`, `Orders`
6. Share the sheet with the service account email

## Usage Examples

### Customer Interactions

- **Price Query**: "What's the price of Black Abaya M?"
- **Order Creation**: "I want to order Black Abaya M quantity 2"
- **Policy Info**: "What's your return policy?"
- **Order Status**: "Check status of ORD-123456"

### Multi-Language Support

The agent automatically detects Urdu text and translates responses accordingly.

## Architecture

```
app/
├── main.py          # FastAPI webhook endpoints
├── handlers.py      # Core message processing logic
├── chains.py        # LangChain LLM chains
├── whatsapp.py      # WhatsApp API integration
├── sheets.py        # Google Sheets data layer
├── utils.py         # Utility functions
└── invoice.py       # PDF invoice generation
```

## LLM Configuration

The system uses different LLMs for different tasks:

- **Intent Routing**: OpenAI GPT-4 (primary)
- **Translation**: Ollama (default) or OpenAI/Gemini
- **Policy Guarding**: OpenAI GPT-4
- **Product Extraction**: OpenAI GPT-4

## Development

### Adding New Intents

1. Update the router prompt in `chains.py`
2. Add handling logic in `handlers.py`
3. Test with sample messages

### Customizing Responses

Modify the prompt templates in `chains.py` to adjust AI behavior and response style.

## Troubleshooting

- **Webhook Verification**: Ensure `WA_VERIFY_TOKEN` matches Meta's configuration
- **Translation Issues**: Check Ollama is running if using local translation
- **Sheets Access**: Verify service account permissions and sheet sharing
- **API Limits**: Monitor OpenAI rate limits for high-volume usage

## License

MIT License - see LICENSE file for details.
