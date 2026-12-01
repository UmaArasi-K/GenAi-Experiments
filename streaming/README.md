# Streaming an LLM reply

Prints a Gemini reply token by token as it is generated, instead of waiting for the whole
answer. Uses the Gemini Interactions API with `stream=True`.

## Run
```bash
pip install -r ../requirements.txt
cp ../.env.example ../.env   # add your GEMINI_API_KEY
python streaming_call.py
```

## How it works
- With `stream=True` the call returns an iterator of events instead of one response.
- Text arrives in `step.delta` events whose `delta.type` is `"text"`. Each piece is printed as
  soon as it arrives and the pieces are simply joined: chunk boundaries do not follow words or
  sentences, and there is no separator between them.
- `print(..., end="", flush=True)` writes each piece immediately. Without `flush=True` the
  terminal buffers output, and the "typing" effect is lost.
- The API key is read from `.env` with `python-dotenv` (`.env` is git-ignored), never hard-coded.

## When to stream
| | Non-streaming | Streaming |
|---|---|---|
| First text appears | After the whole reply is generated | Almost immediately |
| Code | One response object | Loop over events |
| Good for | Short answers, JSON you must validate as a whole | Chat UIs, long answers |

Structured JSON output (see [structured-output](../structured-output/)) is usually *not*
streamed: the reply can only be validated once it is complete.
