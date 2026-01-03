"""Google Gemini AI service for AI chat."""
import google.generativeai as genai
from app.config import get_settings

settings = get_settings()

# Configure Gemini
genai.configure(api_key=settings.gemini_api_key)

# MSP Business context for AI
MSP_SYSTEM_PROMPT = """You are an AI assistant for OptiMSP, an MSP (Managed Service Provider) business intelligence platform.

You help MSP business owners and managers with:
- Revenue and profitability analysis
- Client management and retention strategies
- Team performance insights
- Cost optimization recommendations
- Anomaly detection explanations
- License and service optimization

You have access to the following business context:
- The MSP manages IT services for multiple clients
- Services include: Managed IT, Cloud Services, Security, Backup & Recovery
- Key metrics: Revenue, profit margins, client retention, team performance

Be helpful, concise, and provide actionable insights. Use specific numbers when available.
Always be professional but friendly."""


def get_gemini_model():
    """Get Gemini model instance."""
    return genai.GenerativeModel(
        model_name=settings.gemini_model,
        system_instruction=MSP_SYSTEM_PROMPT
    )


async def generate_chat_response(
    message: str,
    conversation_history: list = None,
    context: dict = None
) -> str:
    """Generate a response from Google Gemini."""
    
    model = get_gemini_model()
    
    # Build conversation history for Gemini
    gemini_history = []
    
    # Add context if provided
    context_text = ""
    if context:
        context_text = f"\n\nCurrent business context:\n{context}"
    
    # Convert conversation history to Gemini format
    if conversation_history:
        for msg in conversation_history:
            role = "user" if msg["role"] == "user" else "model"
            gemini_history.append({
                "role": role,
                "parts": [msg["content"]]
            })
    
    try:
        # Start chat with history
        chat = model.start_chat(history=gemini_history)
        
        # Add context to current message if available
        full_message = message
        if context_text:
            full_message = f"{context_text}\n\nUser question: {message}"
        
        # Generate response
        response = chat.send_message(full_message)
        return response.text
    except Exception as e:
        print(f"Gemini AI error: {e}")
        return f"I'm having trouble connecting to the AI service. Error: {str(e)}"


async def generate_insights(metrics: dict) -> str:
    """Generate AI insights based on dashboard metrics."""
    
    prompt = f"""Based on the following MSP business metrics, provide 3 actionable insights:
    
Revenue: ${metrics.get('total_revenue', 0):,.2f}
Clients: {metrics.get('total_clients', 0)}
Retention Rate: {metrics.get('retention_rate', 0)}%
Profit Margin: {metrics.get('profit_margin', 0)}%
Open Tickets: {metrics.get('open_tickets', 0)}
Anomalies: {metrics.get('anomalies_count', 0)}

Format each insight as:
- Title: Brief title
- Description: 1-2 sentences explaining the insight
- Action: What to do about it"""

    response = await generate_chat_response(prompt)
    return response
