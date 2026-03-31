# RagFlow Knowledge Base Skill

Connect to your RagFlow instance to query knowledge bases for product and technical information.

## Features

- 🔍 Query any RagFlow knowledge base via API
- 🧠 Auto-route questions to the right knowledge base based on keywords
- ⚡ Fast OpenAI-compatible API integration
- 🔑 Secure credential management via config file

## Prerequisites

- A running RagFlow instance (self-hosted or cloud)
- RagFlow API key
- At least one knowledge base configured in RagFlow

## Installation

1. Clone this skill to your OpenClaw skills directory
2. Edit `config.json` with your RagFlow connection details

## Configuration

Edit `config.json`:

```json
{
  "api_key": "your-ragflow-api-key",
  "host": "http://your-ragflow-host",
  "port": "80",
  "assistants": {
    "default": {
      "chat_id": "your-knowledge-base-chat-id",
      "name": "Default KB",
      "description": "Default knowledge base"
    },
    "alternative": {
      "chat_id": "another-knowledge-base-chat-id",
      "name": "Alternative KB",
      "description": "Alternative knowledge base"
    }
  },
  "default_assistant": "default"
}
```

### How to get your credentials

1. Log in to your RagFlow dashboard
2. Go to API Keys → Create a new API key
3. Go to your knowledge base (Assistant) → Copy the chat_id from the URL or API

## Usage

### From command line

```bash
# Auto-select knowledge base
python query.py "your question"

# Force a specific knowledge base
python query.py --assistant default "your question"
```

### From OpenClaw

The skill automatically activates when you ask about topics matching your knowledge base keywords. You can also explicitly trigger it by mentioning "ragflow", "kb", or "knowledge base".

## Auto-Routing

The script automatically detects which knowledge base to use based on question keywords. Edit the `detect_assistant()` function in `query.py` to customize routing logic.

## Customization

### Adding new knowledge bases

1. Add a new entry in `config.json` under `assistants`
2. Update `detect_assistant()` in `query.py` with trigger keywords
3. Update the routing table in `SKILL.md`

### Adjusting timeouts

Default timeout is 10s connect, 120s read. Modify in `query.py`:
```python
r = requests.post(url, headers=headers, json=payload, timeout=(10, 120))
```

## License

MIT
