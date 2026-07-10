import os
import sys
import google.generativeai as genai
from config import settings # Import the Pydantic settings

def main():
    """
    Main function to run the LLM interaction prototype.
    It initializes the model and enters a chat loop.
    """
    # Ensure the API key is set before proceeding
    if not settings.api_key:
        print("Error: GEMINI_API_KEY environment variable not set.", file=sys.stderr)
        print("Please set it before running the application.", file=sys.stderr)
        print("Example: export GEMINI_API_KEY='YOUR_API_KEY'", file=sys.stderr)
        sys.exit(1)

    # Configure the Google Generative AI client with the API key
    genai.configure(api_key=settings.api_key)

    # Attempt to initialize the Generative Model
    try:
        model = genai.GenerativeModel(
            model_name=settings.model_name,
            generation_config={
                "temperature": settings.temperature,
                "max_output_tokens": settings.max_tokens,
            },
        )
    except Exception as e:
        print(f"Error initializing model '{settings.model_name}': {e}", file=sys.stderr)
        if "Bad model name" in str(e) or "invalid model" in str(e):
             print(f"It's possible '{settings.model_name}' is not a valid or accessible model ID.", file=sys.stderr)
             print("Please check the model name in config.py or your access permissions.", file=sys.stderr)
             print("Consider trying 'gemini-1.5-flash' or 'gemini-pro' if available.", file=sys.stderr)
        sys.exit(1)

    print(f"--- LLM Prototype using {settings.model_name} ---")
    print("This prototype demonstrates efficient LLM interaction via API.")
    print("Type your prompt and press Enter. Type 'exit' to quit.")
    print("-" * 50)

    # Start a chat session to maintain conversation history
    chat = model.start_chat(history=[])

    while True:
        try:
            user_input = input("\n🧑 You: ")
            if user_input.lower().strip() == 'exit':
                print("Exiting chat. Goodbye!")
                break

            if not user_input.strip():
                print("🤖 Please enter a non-empty prompt.")
                continue

            # Send the user's message to the model and get a response
            response = chat.send_message(user_input)
            print(f"🤖 LLM: {response.text}")

        except genai.types.BlockedPromptException as e:
            print(f"🚫 Error: Your prompt was blocked due to safety concerns. Details: {e}", file=sys.stderr)
            print("Please try rephrasing your prompt.", file=sys.stderr)
        except Exception as e:
            print(f"❌ An unexpected error occurred during interaction: {e}", file=sys.stderr)
            print("Please check your network connection or API key validity.", file=sys.stderr)

if __name__ == "__main__":
    main()
