import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
    raise RuntimeError("Api key not found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Daniels chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt missing")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()


messages = [
    {
        "role": "user",
        "content": args.user_prompt
    },
]

response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
)

# Make sure usage exists
if response.usage is None:
    raise RuntimeError("No usage information returned. The API request may have failed.")


def main():
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
