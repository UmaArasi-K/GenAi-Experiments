# genai-experiments

Small, focused experiments with LLM APIs (Gemini, Python). Each folder is one idea,
with a runnable script and notes on what worked and what didn't.

| Folder | What it covers |
|--------|----------------|
| [structured-output](structured-output/) | Ticket triage returning schema-validated JSON (Pydantic), prompt rules for multi-issue tickets, a silent schema failure on one model |
| [streaming](streaming/) | Streaming vs non-streaming calls, API key handling, how streamed text arrives |

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env     # then add your own GEMINI_API_KEY
```
`.env` is git-ignored. Never commit real keys.

## Related
- [support-copilot](https://github.com/UmaArasi-K/support-copilot) — GenAI support copilot that triages tickets, answers from help docs with citations, and escalates to a human (in progress).

## About
I'm a .NET developer (about 1.8 years) moving into GenAI / AI engineering. These
experiments are where I test one idea at a time before using it in a larger project.
