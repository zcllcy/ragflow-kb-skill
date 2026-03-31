# -*- coding: utf-8 -*-
"""
RagFlow Knowledge Base Query Script
Usage: 
  python query.py "your question"
  python query.py --assistant default "your question"
"""
import sys
import json
import os
import requests

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Load config
script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, 'config.json')

if not os.path.exists(config_path):
    print(f"Error: config.json not found at {config_path}")
    print("Please copy config.example.json to config.json and fill in your credentials.")
    sys.exit(1)

with open(config_path, 'r', encoding='utf-8') as f:
    config = json.load(f)

API_KEY = config['api_key']
HOST = config['host']
PORT = config['port']

def detect_assistant(question: str) -> str:
    """Auto-detect which assistant to use based on question keywords.
    
    Customize this function to route questions to the right knowledge base.
    Add your own keyword lists for each assistant defined in config.json.
    """
    q = question.lower()
    
    # Define keyword routing rules
    # Each entry maps assistant names to their trigger keywords
    routing_rules = {
        # 'alternative': ['keyword1', 'keyword2', ...],
        # Add your routing rules here, for example:
        # 'technical': ['spec', 'datasheet', 'parameter', ...],
        # 'product': ['price', 'stock', 'availability', ...],
    }
    
    for assistant, keywords in routing_rules.items():
        for kw in keywords:
            if kw in q:
                return assistant
    
    return config.get('default_assistant', 'default')

def query(question: str, assistant: str = None) -> str:
    """Query RagFlow knowledge base and return answer."""
    
    # Auto-detect assistant if not specified
    if not assistant:
        assistant = detect_assistant(question)
    
    # Get chat_id for assistant
    assistants = config.get('assistants', {})
    if assistant in assistants:
        chat_id = assistants[assistant]['chat_id']
        assistant_name = assistants[assistant].get('name', assistant)
    else:
        chat_id = config.get('chat_id', assistants.get('default', {}).get('chat_id', ''))
        assistant_name = 'knowledge base'
    
    url = f'{HOST}:{PORT}/api/v1/chats_openai/{chat_id}/chat/completions'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + API_KEY,
    }
    payload = {
        'model': 'model',
        'messages': [{'role': 'user', 'content': question}],
        'stream': False,
        'extra_body': {'enable_thinking': False}
    }
    
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=(10, 120))
        r.raise_for_status()
        
        data = r.json()
        
        # OpenAI format response
        if 'choices' in data and data['choices']:
            return data['choices'][0]['message']['content']
        
        # Alternative RagFlow format
        if 'data' in data and isinstance(data['data'], dict):
            return data['data'].get('content', r.text)
        
        return r.text
        
    except requests.exceptions.Timeout:
        return "Error: Request timed out"
    except requests.exceptions.RequestException as e:
        return f"Error: {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python query.py \"your question\" [--assistant <assistant_name>]")
        print(f"Available assistants: {list(config.get('assistants', {}).keys())}")
        sys.exit(1)
    
    # Parse arguments
    args = sys.argv[1:]
    assistant = None
    question_parts = []
    
    i = 0
    while i < len(args):
        if args[i] == '--assistant' and i + 1 < len(args):
            assistant = args[i + 1]
            i += 2
        else:
            question_parts.append(args[i])
            i += 1
    
    question = ' '.join(question_parts)
    result = query(question, assistant)
    print(result)
