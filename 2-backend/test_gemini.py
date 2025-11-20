"""
Test script to verify Gemini API is working
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("="*60)
print("GEMINI API TEST")
print("="*60)

# Check if API key is loaded
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    print(f"✓ API Key found: {api_key[:10]}...{api_key[-5:]}")
else:
    print("✗ API Key NOT found!")
    print("\nPlease set GEMINI_API_KEY in .env file or environment variable")
    exit(1)

# Try to import google.generativeai
try:
    import google.generativeai as genai
    print("✓ google-generativeai package installed")
except ImportError:
    print("✗ google-generativeai NOT installed")
    print("\nInstall with: pip install google-generativeai")
    exit(1)

# Configure Gemini
try:
    genai.configure(api_key=api_key)
    print("✓ Gemini API configured")
except Exception as e:
    print(f"✗ Error configuring Gemini: {e}")
    exit(1)

# Create model
try:
    # Use gemini-2.5-flash which is stable and available
    model = genai.GenerativeModel('gemini-2.5-flash')
    print("✓ Gemini model created (gemini-2.5-flash)")
except Exception as e:
    print(f"✗ Error creating model: {e}")
    exit(1)

# Test generation
print("\n" + "="*60)
print("TESTING API CALL")
print("="*60)

try:
    print("\nSending test prompt...")
    response = model.generate_content("Say 'Hello! I am working correctly.' in one sentence.")
    print(f"\n✓ Response received:")
    print(f"  {response.text}")
    print("\n" + "="*60)
    print("✓ GEMINI API IS WORKING!")
    print("="*60)
except Exception as e:
    print(f"\n✗ Error generating content: {e}")
    print("\nPossible issues:")
    print("1. Invalid API key")
    print("2. API key doesn't have proper permissions")
    print("3. Network connection issue")
    print("4. API rate limit reached")
    exit(1)

# Test with student prediction context
print("\n" + "="*60)
print("TESTING WITH STUDENT CONTEXT")
print("="*60)

try:
    prompt = """You are an AI assistant for student performance prediction.
    
A student has:
- Study hours: 12h/week
- Attendance: 75%
- Assignments: 15/20
- Participation: 7/10
- Total score: 70

Question: How can this student improve their grade?

Provide a brief, helpful response (2-3 sentences)."""

    print("\nSending student prediction prompt...")
    response = model.generate_content(prompt)
    print(f"\n✓ Response received:")
    print(f"  {response.text}")
    print("\n" + "="*60)
    print("✓ CONTEXT-AWARE RESPONSES WORKING!")
    print("="*60)
except Exception as e:
    print(f"\n✗ Error with context: {e}")
    exit(1)

print("\n" + "="*60)
print("ALL TESTS PASSED! ✓")
print("="*60)
print("\nYour Gemini API is configured correctly and ready to use!")
print("You can now start the backend server:")
print("  python backend/main_simple.py")
