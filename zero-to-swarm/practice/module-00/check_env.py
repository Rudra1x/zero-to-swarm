import os
import sys

from dotenv import load_dotenv

def mask(secret: str) -> str:
    if len(secret) <= 8:
        return "*" * len(secret)
    
    return f"{secret[:4]}....{secret[-4:]}"

def main()-> int:
    print(f"Python: {sys.version.split()[0]} ({sys.executable})")

    loaded = load_dotenv()
    print(f".env : {'loaded' if loaded else 'Not Found'}")

    key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

    if not key:
        print("DEEPSEEK_API_KEY is missing. Add it to your .env file.")
        return 1

    print(f"Key: {mask(key)}")
    print(f"URL: {base_url}")
    print(f"Model: {model}")
    print("Environment looks good!")
    return 0 


if __name__ == "__main__":
    sys.exit(main())