# Simple ChatBot

A simple Streamlit chatbot that uses Google GenAI (`google-genai`) to answer questions from a prompt box.

## Features

- Streamlit web UI
- Google Gemini API integration
- Local `.env` support for keeping your API key private

## Project Structure

- `codes/app.py` - main Streamlit app
- `codes/requirements.txt` - Python dependencies
- `.env.example` - template for your local environment file

## Setup

1. Install dependencies:

```bash
pip install -r codes/requirements.txt
```

2. Create your local environment file:

```bash
copy .env.example codes\.env
```

3. Put your Google API key into `codes/.env`:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

4. Run the app:

```bash
streamlit run codes/app.py
```

## GitHub Upload

Before pushing to GitHub, make sure you do not commit `codes/.env` or any other secret files. The provided `.gitignore` already excludes them.

## Notes

- `codes/app.py` uses `python-dotenv` to load environment variables automatically.
- If you ever shared your real API key, rotate it in your Google AI settings and use a new one.

