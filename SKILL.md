---
name: ragflow-kb
description: |
  Connect to a RagFlow knowledge base via API to query product, technical, or domain-specific information. Automatically routes questions to the right knowledge base based on keywords. Trigger when the user asks about topics in your knowledge bases, mentions "ragflow", "knowledge base", or "kb".
metadata: {"openclaw": {"emoji": "📚"}}
---

# RagFlow Knowledge Base

Query your self-hosted RagFlow knowledge base to retrieve domain-specific information.

## Usage

```bash
# Auto-select knowledge base based on keywords
python query.py "your question"

# Force a specific knowledge base
python query.py --assistant default "your question"
python query.py --assistant alternative "your question"
```

## Configuration

Before using, edit `config.json` with your RagFlow credentials:

1. **api_key** — Get from RagFlow dashboard → API Keys
2. **host** — Your RagFlow server URL (e.g. `http://localhost` or `http://your-server-ip`)
3. **port** — RagFlow API port (default: `80`)
4. **assistants** — Map of knowledge bases with their chat_id and description
5. **default_assistant** — Which knowledge base to use when no keyword matches

## Auto-Routing

The script detects which knowledge base to query based on question keywords. To customize, edit the `detect_assistant()` function in `query.py`.

## Files

| File | Description |
|------|-------------|
| `config.json` | Your credentials (gitignored, create from config.example.json) |
| `config.example.json` | Template configuration file |
| `query.py` | Query script with auto-routing logic |
