# Langfuse login test

Simple script to verify a Langfuse API key is valid by attempting requests to common health endpoints.

Usage:

1. Ensure your API keys and `LANGFUSE_BASE_URL` are defined in a `.env` or `env` file at the project root. Example:

```
LANGFUSE_SECRET_KEY="sk-..."
LANGFUSE_BASE_URL="https://us.cloud.langfuse.com"
```

2. Install requirements:

```bash
pip install -r requirements.txt
```

3. Run the test:

```bash
python src/test_langfuse.py
```
