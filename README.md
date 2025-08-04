# agentic-token-mvp

A minimum viable product for a Python agent that uses token-based authentication to interact with an API.

## Project Structure

```
agentic-token-mvp/
├── agent/
│   ├── __init__.py
│   ├── agent.py          # Agent class
│   ├── auth.py           # AuthService class
│   ├── client.py         # ApiClient class
│   ├── exceptions.py     # Custom exception definitions
│   ├── nlp.py            # Natural language understanding for topic extraction
│   └── planner.py        # LLM summarizer using mistral-small via Mistral's official API
├── tests/
│   ├── conftest.py
│   ├── test_agent.py
│   ├── test_auth.py
│   ├── test_client.py
│   └── test_auth.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the main application:

```bash
python main.py
```

## Running Tests

```bash
pytest
```