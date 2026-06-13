# LLM Sprint — Week 1: CLI Chatbot

A terminal-based AI chatbot built during Week 1 of a structured
AI engineering sprint. Learning artifact documenting foundational
LLM API skills — not a product feature, but the foundation
PathAI's backend is built on.

## What this demonstrates

- LLM API integration via OpenAI-compatible REST endpoint
- Streaming token output to terminal
- Stateless conversation management via manually built message arrays
- System prompt injection for persona shaping (career coach)
- Error handling: empty input, API failures, KeyboardInterrupt

## Prerequisites

- Python 3.10+
- [LM Studio](https://lmstudio.ai) running locally with a chat
  model loaded and the local server enabled

## Setup

1. `python -m venv venv && source venv/bin/activate`
2. `pip install -r requirements.txt`
3. Start LM Studio → load a model → enable local server
4. `python chatbot.py`

## Stack

- **Model:** Local LLM via LM Studio (`http://localhost:1234/v1`)
- **Protocol:** OpenAI-compatible chat completions API
- **Week 4:** Base URL and API key will update to Anthropic API
  for PathAI deployment

## Sprint context

This chatbot's core logic gets wrapped in a FastAPI `POST /chat`
endpoint (Week 1 weekend), then powers PathAI's resume analysis
pipeline by Week 4.

| Week | Focus                        | Output                              |
| ---- | ---------------------------- | ----------------------------------- |
| 1    | LLM API fundamentals         | This CLI chatbot                    |
| 2    | Embeddings + semantic search | Vector search over job descriptions |
| 3    | RAG from scratch             | Resume in → fit analysis out        |
| 4    | Wire into PathAI             | Live deployed feature               |
