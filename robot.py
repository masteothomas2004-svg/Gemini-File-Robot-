import os
import sys
from openai import OpenAI

# CONFIGURATION
API_KEY = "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"
BASE_URL = "https://openrouter.ai/api/v1"

# List of models to try (First one is preferred, second is backup)
MODELS = [
    "google/gemini-2.0-flash-001",           # Standard Flash (often free/cheap)
    "meta-llama/llama-3.3-70b-instruct:free" # Reliable free backup
]

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

def get_python_code_from_llm(user_prompt):
    system_prompt = """
    You are a Python coding assistant. Output ONLY valid Python code.
    RULES:
    1. ALWAYS import necessary modules at the start of your code (e.g., import os, import glob, import shutil).
    2. No markdown, no backticks, no explanations.
    3. If asked to find files, use glob and print the full path.
    """
    
    # Try the first model, if it fails, try the backup
    for model_id in MODELS:
        try:
            print(f"   (Connecting to {model_id}...)")
            completion = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            return completion.choices[0].message.content.strip()
        except Exception as e:
            print(f"   ⚠️ Model {model_id} failed. Trying next...")
            continue
            return "# Error: Could not connect to any AI models."
           

def main():
    print("--- ROBOT READY ---")
    print(f"Models queued: {MODELS}")
    
    while True:
        user_input = input("\n🤖 Command: ")
        if user_input.lower() in ['exit', 'quit']:
            break
            
        print("Thinking...")
        code = get_python_code_from_llm(user_input)
        
        # Clean markdown if the AI adds it
        code = code.replace("```python", "").replace("```", "").strip()
        
        # Safety Check: Don't run if it's an error comment
        if code.startswith("# Error"):
            print(f"❌ AI Failure: {code}")
            continue

        print(f"\nEXECUTING:\n{code}\n")
        try:
            exec(code)
        except Exception as e:
            print(f"Execution Error: {e}")

if __name__ == "__main__":
    main()