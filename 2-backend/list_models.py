"""
List available Gemini models
"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found")
    exit(1)

genai.configure(api_key=api_key)

print("Available Gemini models:")
print("="*60)

try:
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"\n✓ {model.name}")
            print(f"  Display Name: {model.display_name}")
            print(f"  Description: {model.description[:100]}...")
except Exception as e:
    print(f"Error listing models: {e}")
    print("\nTrying common model names...")
    
    # Try common models
    common_models = [
        'models/gemini-pro',
        'models/gemini-1.5-pro',
        'models/gemini-1.5-flash',
        'gemini-pro',
        'gemini-1.5-pro',
        'gemini-1.5-flash'
    ]
    
    for model_name in common_models:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Say 'OK'")
            print(f"✓ {model_name} - WORKS!")
            break
        except Exception as e:
            print(f"✗ {model_name} - {str(e)[:50]}")
