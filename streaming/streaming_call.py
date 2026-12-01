import os
from dotenv import load_dotenv
from google import genai


def CallLLM():
    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    interaction = client.interactions.create(
        model="gemini-3.1-flash-lite",
        input="Explain vector embeddings in simpler terms",
        stream=True
    )
    for events in interaction:
        if events.event_type == "step.delta":
            if events.delta.type == "text":
                print(events.delta.text, end="", flush=True)
# adding flush=True helps in creating a faster output,
# since usually to enter in screen it would take some time,
# this is avoided by using flush.


if __name__ == "__main__":
    load_dotenv()
    CallLLM()
