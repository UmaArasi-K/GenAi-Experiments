# Structured output: support-ticket triage

Classifies a support ticket into a topic and an urgency level and returns it as JSON,
validated against a Pydantic schema (`Ticket`). Uses the Gemini Interactions API with
`response_format` and `temperature=0`.

## Run
```bash
pip install -r ../requirements.txt
cp ../.env.example ../.env   # add your GEMINI_API_KEY
python ticket_triage.py
```

## What I learned
- On `gemini-2.5-flash-lite` the reply came back as prose instead of JSON, even though a
  schema was passed. No error was raised. The same code worked on `gemini-3.5-flash-lite`.
  An API can accept a parameter and not honor it, so I validate the output with
  `model_validate_json` instead of trusting its shape.
- `temperature=0` did not make an ambiguous prompt deterministic. Tickets with several
  issues (for example "app is slow and also billing looks wrong") needed explicit rules in
  the prompt: rate by the most severe issue, and choose the topic of that same issue.
- Still to check: why the 2.5 model ignored the schema on this API surface.

This is the groundwork for [support-copilot](https://github.com/UmaArasi-K/support-copilot),
which adds retrieval over help docs, citations, and escalation to a human.
