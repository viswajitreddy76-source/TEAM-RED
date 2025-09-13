# Personal Finance Chatbot

This project is an intelligent conversational AI system leveraging IBM's generative AI models, Watson services, and HuggingFace for personalized financial guidance. It provides:

- Customized advice on savings, taxes, and investments
- AI-generated budget summaries
- Spending insights and suggestions
- Demographic-aware communication (student vs. professional)
- Natural, context-aware conversations using advanced NLP

## Technologies
- Python
- Streamlit
- IBM Watson & Granite
- HuggingFace

## Getting Started

### Prerequisites
- Python 3.8+
- API keys for IBM Watson, IBM Granite, HuggingFace, Google Gemini, and OpenAI

### Setup Instructions

1. **Clone the repository** (if not already done)

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Keys**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env file and add your actual API keys
   # Replace all "your_*_api_key_here" values with your real API keys
   ```

4. **Required API Keys**
   - `HUGGINGFACE_API_KEY` - **Required for IBM Granite models** (Get from https://huggingface.co/settings/tokens)
   - `GEMINI_API_KEY` - Your Google Gemini API key (Optional)
   - `OPENAI_API_KEY` - Your OpenAI API key (Optional)
   - `IBM_WATSON_API_KEY` - Your IBM Watson API key (Optional)
   
   **Note**: IBM Granite models are hosted on HuggingFace, so you need a HuggingFace API key to access them, not a separate IBM API key.

5. **Run the application**
   ```bash
   streamlit run src/app.py
   ```

### Security Note
- Never commit your `.env` file to version control
- Use the `.env.example` file as a template
- All API keys are loaded from environment variables for security

## Project Structure
- `src/` - Source code
- `data/` - Data files
- `config/` - Configuration files
- `.github/` - Project instructions

## License
MIT