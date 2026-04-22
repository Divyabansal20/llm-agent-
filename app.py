import os
import sys
import requests
from dotenv import load_dotenv

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("Error: OPENROUTER_API_KEY is not set or is invalid.")
        print("Please check your .env file and ensure you have added a valid API key.")
        sys.exit(1)

    print("Welcome to the AI Question CLI!")
    print("Type your question below (or press Ctrl+C to exit):")
    
    try:
        user_input = input("\nYour question: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting...")
        sys.exit(0)

    # Basic input validation
    if not user_input:
        print("Error: Question cannot be empty.")
        sys.exit(1)

    print("\nSending request to OpenRouter API...\n")

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "google/gemma-3-12b-it:free",
        "messages": [
            {"role": "user", "content": user_input}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract the content from the response
        if "choices" in data and len(data["choices"]) > 0:
            content = data["choices"][0].get("message", {}).get("content", "")
            if content:
                print("--- Response ---")
                print(content.strip())
                print("----------------")
            else:
                print("Error: Received an empty response from the model.")
        else:
            print("Error: Unexpected API response format.")
            print("Raw response:", data)
            
    except requests.exceptions.RequestException as e:
        print(f"Error during API request: {e}")
        if e.response is not None:
             print("Response details:", e.response.text)
        sys.exit(1)

if __name__ == "__main__":
    main()
