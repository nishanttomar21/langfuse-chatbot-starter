import os
from dotenv import load_dotenv
from openai import OpenAI
from langfuse import get_client, observe
from datetime import datetime
import importlib.metadata

# Load environment variables
load_dotenv()

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
langfuse = get_client()

@observe(name="chat_with_tracking", as_type="generation")
def chat_with_tracking(prompt, user_id="nishant_tomar"):
    """Send prompt to OpenAI and track with Langfuse via decorator"""
    response = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[  # type: ignore
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=150
    )
    response_text = response.choices[0].message.content
    return response_text

def main():
    print()
    print("-" * 40)
    print("Simple Chatbot with Langfuse Tracking")
    print("-" * 40)
    print()
    sample_prompts = [
        "What is machine learning?",
        "Explain Python in one sentence.",
        "What's the weather like on Mars?",
        "Tell me a fun fact about dolphins."
    ]

    for i, prompt in enumerate(sample_prompts, 1):
        print(f"\nQuery {i}: {prompt}")
        try:
            response = chat_with_tracking(prompt, user_id=f"nishant_tomar_{i}")
            print(f"Response: {response}")
        except Exception as e:
            print(f"Error: {e}")

    langfuse.flush()
    print("\nAll queries completed! Check your Langfuse dashboard.")

if __name__ == "__main__":
    main()
