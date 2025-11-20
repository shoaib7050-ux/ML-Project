"""
Quick configuration check for Gemini API
"""
import os
import sys

print("="*60)
print("CONFIGURATION CHECK")
print("="*60)

# Check 1: .env file exists
print("\n1. Checking .env file...")
if os.path.exists(".env"):
    print("   ✓ .env file exists")
    with open(".env", "r") as f:
        content = f.read()
        if "GEMINI_API_KEY" in content:
            print("   ✓ GEMINI_API_KEY found in .env file")
        else:
            print("   ✗ GEMINI_API_KEY NOT found in .env file")
            sys.exit(1)
else:
    print("   ✗ .env file NOT found")
    sys.exit(1)

# Check 2: Load dotenv
print("\n2. Checking python-dotenv...")
try:
    from dotenv import load_dotenv
    print("   ✓ python-dotenv installed")
    load_dotenv()
    print("   ✓ .env file loaded")
except ImportError:
    print("   ✗ python-dotenv NOT installed")
    print("   Install with: pip install python-dotenv")
    sys.exit(1)

# Check 3: Environment variable
print("\n3. Checking environment variable...")
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    print(f"   ✓ GEMINI_API_KEY loaded: {api_key[:10]}...{api_key[-5:]}")
else:
    print("   ✗ GEMINI_API_KEY NOT loaded from environment")
    sys.exit(1)

# Check 4: google-generativeai package
print("\n4. Checking google-generativeai package...")
try:
    import google.generativeai as genai
    print("   ✓ google-generativeai installed")
except ImportError:
    print("   ✗ google-generativeai NOT installed")
    print("   Install with: pip install google-generativeai")
    sys.exit(1)

# Check 5: Configure Gemini
print("\n5. Configuring Gemini API...")
try:
    genai.configure(api_key=api_key)
    print("   ✓ Gemini API configured")
except Exception as e:
    print(f"   ✗ Error configuring Gemini: {e}")
    sys.exit(1)

# Check 6: Create model
print("\n6. Creating Gemini model...")
try:
    # Use gemini-2.5-flash which is stable and available
    model = genai.GenerativeModel('gemini-2.5-flash')
    print("   ✓ Gemini model created (gemini-2.5-flash)")
except Exception as e:
    print(f"   ✗ Error creating model: {e}")
    sys.exit(1)

# Check 7: Test API call
print("\n7. Testing API call...")
try:
    response = model.generate_content("Say 'Working!' in one word.")
    print(f"   ✓ API call successful")
    print(f"   Response: {response.text}")
except Exception as e:
    print(f"   ✗ API call failed: {e}")
    print("\n   Possible issues:")
    print("   - Invalid API key")
    print("   - Network connection problem")
    print("   - API rate limit reached")
    print("   - API key doesn't have proper permissions")
    sys.exit(1)

print("\n" + "="*60)
print("✓ ALL CHECKS PASSED!")
print("="*60)
print("\nYour Gemini API is configured correctly!")
print("\nNext steps:")
print("1. Start backend: python backend/main_simple.py")
print("2. Open web interface: http://localhost:5173")
print("3. Go to 'AI Assistant' page")
print("4. Start chatting!")
print("\n" + "="*60)
