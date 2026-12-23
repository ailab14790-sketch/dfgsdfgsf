# AI Research Agent

An AI-powered research assistant built with CrewAI, Google Gemini, DuckDuckGo and Streamlit.

## Features
- One CrewAI research agent
- Gemini 2.5 Flash integration
- DuckDuckGo web search
- Research report displayed in Streamlit
- Download reports as Markdown

## Project files
- `app.py` — Streamlit user interface
- `research_crew.py` — CrewAI agent, task and search tool
- `requirements.txt` — Python dependencies
- `.streamlit/config.toml` — Streamlit theme

## API key
In Streamlit Community Cloud, open your app's Settings → Secrets and add:

```toml
GEMINI_API_KEY = "your_actual_api_key"
```

Do not commit your API key to GitHub.

## Deploy
1. Upload this folder's contents to a GitHub repository.
2. Create an app in Streamlit Community Cloud.
3. Select `app.py` as the main file.
4. Choose Python 3.12 if available.
5. Add the Gemini API key to Streamlit Secrets.
6. Deploy.

Model configured: `gemini/gemini-2.5-flash`.
