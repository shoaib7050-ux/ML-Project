"""
AI Chatbot using OpenRouter API for student prediction queries
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
import json
import requests
from pathlib import Path

# Load environment variables from .env file FIRST
try:
    from dotenv import load_dotenv
    
    # Get the directory where this file is located
    current_dir = Path(__file__).parent
    env_path = current_dir / '.env'
    
    # Load .env file
    load_dotenv(dotenv_path=env_path)
    print(f"[CHATBOT] ✓ Environment variables loaded from {env_path}")
except ImportError:
    print("[CHATBOT] ⚠ python-dotenv not installed")
except Exception as e:
    print(f"[CHATBOT] ⚠ Error loading .env: {e}")

router = APIRouter()

# Try to import and configure Gemini
GEMINI_AVAILABLE = False
genai = None
try:
    import google.generativeai as genai
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    if GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
        GEMINI_AVAILABLE = True
        print(f"[CHATBOT] ✓ Gemini API Key found: {GEMINI_API_KEY[:10]}...{GEMINI_API_KEY[-5:]}")
        print("[CHATBOT] ✓ Using Google Gemini API")
    else:
        print("[CHATBOT] ✗ Gemini API Key NOT found")
except ImportError:
    print("[CHATBOT] ⚠ google-generativeai not installed")
except Exception as e:
    print(f"[CHATBOT] ⚠ Error configuring Gemini: {e}")

# Fallback to OpenRouter if Gemini not available
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

if not GEMINI_AVAILABLE and OPENROUTER_API_KEY:
    print(f"[CHATBOT] ✓ OpenRouter API Key found: {OPENROUTER_API_KEY[:15]}...{OPENROUTER_API_KEY[-5:]}")
    print("[CHATBOT] ✓ Using OpenRouter API as fallback")
elif not GEMINI_AVAILABLE and not OPENROUTER_API_KEY:
    print("[CHATBOT] ✗ No API Key configured (neither Gemini nor OpenRouter)")

# System prompt for the chatbot
SYSTEM_PROMPT = """You are an AI assistant specialized in student performance prediction and academic analytics. 

Your role is to help users understand:
1. Student performance predictions (grades A, B, C, D)
2. Risk assessment and intervention strategies
3. Feature importance (study hours, attendance, assignments, participation, scores)
4. How to improve student outcomes
5. Interpreting prediction results and confidence scores

Key Information:
- The system predicts grades: A (Excellent), B (Good), C (Average), D (Below Average)
- Features used: weekly_self_study_hours (0-40), attendance_percentage (0-100), assignments_submitted (0-20), class_participation (0-10), total_score (0-100)
- Model: Logistic Regression with 100% accuracy
- Risk levels: High (needs immediate intervention), Medium (monitor closely), Low (on track)

Guidelines:
- Be helpful, clear, and educational
- Provide actionable advice for improving student performance
- Explain predictions in simple terms
- Suggest specific interventions for at-risk students
- Use data-driven insights
- Be encouraging and supportive

When users ask about predictions:
- Explain what factors influence the grade
- Suggest improvements for each feature
- Provide realistic expectations
- Recommend intervention strategies

Keep responses concise (2-3 paragraphs max) unless user asks for detailed explanation.
"""


class ChatMessage(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str


class ChatRequest(BaseModel):
    message: str
    history: Optional[List[ChatMessage]] = []
    context: Optional[dict] = None  # Can include current prediction, student data, etc.


class ChatResponse(BaseModel):
    response: str
    timestamp: str


def format_context(context: dict) -> str:
    """Format context information for the chatbot"""
    if not context:
        return ""
    
    context_str = "\n\nCurrent Context:\n"
    
    if "prediction" in context:
        pred = context["prediction"]
        context_str += f"- Predicted Grade: {pred.get('prediction', 'N/A')}\n"
        context_str += f"- Confidence: {pred.get('confidence', 0)*100:.1f}%\n"
        context_str += f"- Probability: {pred.get('probability', 0)*100:.1f}%\n"
    
    if "features" in context:
        feat = context["features"]
        context_str += "\nStudent Features:\n"
        context_str += f"- Weekly Study Hours: {feat.get('weekly_self_study_hours', 0)}\n"
        context_str += f"- Attendance: {feat.get('attendance_percentage', 0)}%\n"
        context_str += f"- Assignments Submitted: {feat.get('assignments_submitted', 0)}/20\n"
        context_str += f"- Class Participation: {feat.get('class_participation', 0)}/10\n"
        context_str += f"- Total Score: {feat.get('total_score', 0)}\n"
    
    if "risk_level" in context:
        context_str += f"\nRisk Level: {context['risk_level']}\n"
    
    if "recommendations" in context:
        context_str += f"\nRecommendations: {context['recommendations']}\n"
    
    return context_str


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chat with AI assistant about student predictions using Gemini or OpenRouter
    """
    print(f"\n[CHAT] Received message: {request.message[:50]}...")
    print(f"[CHAT] GEMINI_AVAILABLE: {GEMINI_AVAILABLE}")
    print(f"[CHAT] OPENROUTER_API_KEY present: {bool(OPENROUTER_API_KEY)}")
    
    if not GEMINI_AVAILABLE and not OPENROUTER_API_KEY:
        print("[CHAT] ERROR: No API key configured")
        raise HTTPException(
            status_code=503,
            detail="AI API key not configured. Please set GEMINI_API_KEY or OPENROUTER_API_KEY in .env file."
        )
    
    try:
        # Use Gemini if available
        if GEMINI_AVAILABLE:
            return await chat_with_gemini(request)
        else:
            return await chat_with_openrouter(request)
    
    except Exception as e:
        print(f"[CHAT] ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")


async def chat_with_gemini(request: ChatRequest):
    """Chat using Google Gemini API"""
    print("[CHAT] Using Gemini API")
    
    try:
        # Build conversation context
        context_str = format_context(request.context) if request.context else ""
        
        # Build conversation history
        conversation_history = ""
        for msg in request.history[-5:]:  # Keep last 5 messages
            role = "User" if msg.role == "user" else "Assistant"
            conversation_history += f"{role}: {msg.content}\n\n"
        
        # Create full prompt
        full_prompt = f"""{SYSTEM_PROMPT}

{context_str}

Previous conversation:
{conversation_history}

User: {request.message}
"""
        
        # Generate response using Gemini
        # Use gemini-2.5-flash which is stable and fast
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(full_prompt)
        ai_response = response.text
        print(f"[CHAT] Successfully used model: gemini-2.5-flash")
        
        print(f"[CHAT] Gemini response received: {len(ai_response)} characters")
        
        from datetime import datetime
        return ChatResponse(
            response=ai_response,
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        print(f"[CHAT] Gemini ERROR: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Gemini API error: {str(e)}")


async def chat_with_openrouter(request: ChatRequest):
    """Chat using OpenRouter API"""
    print("[CHAT] Using OpenRouter API")
    print(f"[CHAT] API Key present: {OPENROUTER_API_KEY[:15]}...")
    
    try:
        # Build conversation history for OpenRouter format
        messages = []
        
        # Add system prompt
        context_str = format_context(request.context) if request.context else ""
        system_message = f"{SYSTEM_PROMPT}\n{context_str}"
        messages.append({
            "role": "system",
            "content": system_message
        })
        
        # Add conversation history
        for msg in request.history[-10:]:  # Keep last 10 messages for context
            messages.append({
                "role": "user" if msg.role == "user" else "assistant",
                "content": msg.content
            })
        
        # Add current user message
        messages.append({
            "role": "user",
            "content": request.message
        })
        
        # Prepare OpenRouter API request
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5173",
            "X-Title": "Student Performance Predictor"
        }
        
        payload = {
            "model": "mistralai/mistral-7b-instruct:free",  # Free model from OpenRouter
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 1000
        }
        
        print("[CHAT] Sending request to OpenRouter API...")
        response = requests.post(
            OPENROUTER_API_URL,
            headers=headers,
            json=payload,
            timeout=30
        )
        
        if response.status_code != 200:
            print(f"[CHAT] ERROR: OpenRouter API returned {response.status_code}")
            print(f"[CHAT] Response: {response.text}")
            raise HTTPException(
                status_code=response.status_code,
                detail=f"OpenRouter API error: {response.text}"
            )
        
        result = response.json()
        ai_response = result["choices"][0]["message"]["content"]
        
        print(f"[CHAT] Response received: {len(ai_response)} characters")
        
        from datetime import datetime
        return ChatResponse(
            response=ai_response,
            timestamp=datetime.now().isoformat()
        )
    
    except requests.exceptions.Timeout:
        print("[CHAT] ERROR: Request timeout")
        raise HTTPException(status_code=504, detail="Request timeout. Please try again.")
    except requests.exceptions.RequestException as e:
        print(f"[CHAT] ERROR: Request failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Network error: {str(e)}")


@router.get("/chat/health")
async def chat_health():
    """Check if chatbot is available"""
    if GEMINI_AVAILABLE:
        return {
            "available": True,
            "provider": "Google Gemini",
            "api_key_configured": True,
            "model": "gemini-2.0-flash-exp"
        }
    elif OPENROUTER_API_KEY:
        return {
            "available": True,
            "provider": "OpenRouter",
            "api_key_configured": True,
            "model": "mistralai/mistral-7b-instruct:free"
        }
    else:
        return {
            "available": False,
            "provider": "None",
            "api_key_configured": False,
            "model": None
        }


@router.post("/chat/suggestions")
async def get_suggestions(features: dict):
    """
    Get AI-powered suggestions for improving student performance
    """
    if not OPENROUTER_API_KEY:
        # Fallback suggestions
        suggestions = []
        
        if features.get("attendance_percentage", 100) < 70:
            suggestions.append("Improve attendance to at least 80%")
        if features.get("weekly_self_study_hours", 40) < 10:
            suggestions.append("Increase study time to 12-15 hours per week")
        if features.get("assignments_submitted", 20) < 12:
            suggestions.append("Complete more assignments (aim for 15+)")
        if features.get("class_participation", 10) < 5:
            suggestions.append("Participate more actively in class")
        if features.get("total_score", 100) < 60:
            suggestions.append("Seek tutoring or additional academic support")
        
        return {"suggestions": suggestions, "ai_powered": False}
    
    try:
        prompt = f"""Based on these student metrics, provide 3-5 specific, actionable suggestions to improve their academic performance:

Weekly Study Hours: {features.get('weekly_self_study_hours', 0)}
Attendance: {features.get('attendance_percentage', 0)}%
Assignments Submitted: {features.get('assignments_submitted', 0)}/20
Class Participation: {features.get('class_participation', 0)}/10
Total Score: {features.get('total_score', 0)}

Provide suggestions as a JSON array of strings. Each suggestion should be specific and actionable.
Format: ["suggestion 1", "suggestion 2", "suggestion 3"]
"""
        
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "mistralai/mistral-7b-instruct:free",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
        
        response = requests.post(OPENROUTER_API_URL, headers=headers, json=payload, timeout=30)
        result = response.json()
        ai_response = result["choices"][0]["message"]["content"]
        
        # Try to parse JSON from response
        try:
            suggestions = json.loads(ai_response)
        except:
            # Fallback: split by newlines and clean up
            suggestions = [
                line.strip().lstrip('-•*').strip() 
                for line in ai_response.split('\n') 
                if line.strip() and not line.strip().startswith('[') and not line.strip().startswith(']')
            ][:5]
        
        return {"suggestions": suggestions, "ai_powered": True}
    
    except Exception as e:
        # Fallback suggestions on error
        return {
            "suggestions": [
                "Maintain consistent study schedule",
                "Attend all classes regularly",
                "Complete assignments on time",
                "Participate actively in discussions",
                "Seek help when needed"
            ],
            "ai_powered": False,
            "error": str(e)
        }
