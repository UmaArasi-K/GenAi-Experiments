import os
from dotenv import load_dotenv
from google import genai
from google.genai.types import HttpOptions
from pydantic import BaseModel
from typing import Literal
import json
import pydantic


class Ticket(BaseModel):
    topic: Literal["billing", "account_access", "bug",
                   "feature_request", "other"]
    urgency: Literal["low", "medium", "high"]
    reason: str


def CallLLM(ticket: str):

    INSTRUCTIONS = """You are a support-ticket triage assistant for a
    finance-oriented company. Classify the ticket below.

    Urgency levels:
    - high: the customer loses access completely, loses money, or faces
    a deadline today. Any billing, payment or charge problem counts as
    high, including a suspected or unclear error.
    - medium: something is broken or wrong, but there is a workaround,
    so it is not highly urgent.
    - low: a question or a cosmetic problem, with no impact and no
    deadline.

    Rules for tickets with more than one issue:
    - Rate urgency by the most severe issue (high > medium > low).
    - Choose the topic of that same most severe issue.
    """
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY"),
        http_options=HttpOptions(api_version="v1")
    )

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=INSTRUCTIONS + "Ticket: " + ticket,
        generation_config={"temperature": 0},
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Ticket.model_json_schema(),
        },
    )
    return (interaction.output_text)


if __name__ == "__main__":
    load_dotenv()

    tickets = [
        "I was charged twice for my subscription this month "
        "and my card is now overdrawn. "
        "Please refund one charge today.",
        "The login page keeps showing a 404 error. "
        "I can't access my account at all.",
        "I'd like to request a feature for "
        "bulk export of reports in CSV format.",
        "app is slow and also billing looks wrong"
    ]

    for i, ticket in enumerate(tickets, 1):
        print(f"\n--- Ticket {i} ---")
        raw_response = None
        try:
            raw_response = CallLLM(ticket)
            result = Ticket.model_validate_json(raw_response)
            print(f"Topic: {result.topic}")
            print(f"Urgency: {result.urgency}")
            print(f"Reason: {result.reason}")
        except pydantic.ValidationError as e:
            print(f"""ERROR response validation error on ticket {i}:
            {e}""")
        except json.JSONDecodeError as e:
            print(f"""ERROR [JSONDecodeError on Ticket {i}]:
                  Invalid JSON format""")
            if raw_response:
                print(f"Raw response: {raw_response}")
            print(f"Parse error details: {e}")
        except KeyError as e:
            print(f"""ERROR [KeyError on Ticket {i}]:
                  Missing required field {e}""")
        except Exception as e:
            print(f"""ERROR [Unexpected error on Ticket {i}]:
                  {type(e).__name__}: {e}""")
