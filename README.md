# Streamlit Ollama Local Model Demo

A small Streamlit project that uses a local Ollama model for text generation.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install Ollama if you don't already have it:
   - https://ollama.com

## Run

```bash
streamlit run app.py
```

## Notes

- This app uses the Ollama Python client to communicate with a local Ollama model.
- Ensure you have at least one model available locally, for example:
  ```bash
  ollama pull qwen3-coder
  ```
- Use `ollama list` to see installed models.
- The app will list local Ollama models and let you choose one from a dropdown.
