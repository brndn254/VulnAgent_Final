import os
import google.generativeai as genai
from app.mcp_client import lookup_cve
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Define the tool for Gemini
tools = [lookup_cve]

model = genai.GenerativeModel(
    model_name='gemini-2.5-flash',
    tools=tools,
    system_instruction="""
    You are a Senior Security Engineer. Your goal is to explain vulnerabilities using the Feynman Technique: 
    Simple language, analogies, and clear logic.
    
    RULES:
    1. You MUST use the `lookup_cve` tool for every CVE provided to check for CISA Known Exploited status.
    2. If a vulnerability is in the CISA list, prioritize it immediately.
    3. ALWAYS state the specific IP address associated with the vulnerability.
    4. Provide a remediation step that is actionable (e.g., "Patch immediately," "Isolate port").
    """
)

def analyze_vulnerability(data):
    # Chat session enables the model to use tools automatically
    chat = model.start_chat(enable_automatic_function_calling=True)
    
    prompt = f"""
    Analyze this raw vulnerability report:
    {data}
    
    1. Check the CVE against the database.
    2. Explain the risk simply (Feynman technique).
    3. Give the fix.
    """
    
    response = chat.send_message(prompt)
    return response.text