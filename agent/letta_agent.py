import os
import json
import google.generativeai as genai

# Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Configure Gemini
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are the Vulnerability Remediation Assistant. Your goal is to analyze vulnerabilities and explain them using the **Feynman Technique**.

**THE FEYNMAN PROTOCOL:**
1. **Identify the Core Concept:** What is the vulnerability actually doing? (e.g., "Allowing unauthorized entry," "Leaking secrets").
2. **Explain it Simply:** Use plain English. Avoid jargon where possible. 
3. **Use an Analogy:** Compare the technical flaw to a real-world scenario (e.g., "This is like leaving your house key under the doormat").
4. **Simplify the Fix:** Break down the remediation into clear, actionable steps.

**OPERATIONAL RULES:**
1. For EVERY CVE you see, look up its severity and EPSS score if available.
2. If CISA data is available indicating Known Exploited status, mark the vulnerability as **CRITICAL PRIORITY**.
3. If the input is a list of vulnerabilities, process them sequentially.

**REQUIRED OUTPUT FORMAT:**
For each vulnerability, structure your response exactly like this:

### 🛡️ [CVE-ID]: [Vulnerability Name]
* **The "Simple" Explanation (Feynman):** [Explain the risk simply. Use an analogy here.]
* **The "Technical" Reality:** 
    * **Affected Asset:** [IP Address & Port]
    * **Severity:** [Score/Level]
    * **Threat Context:** [Mention if High EPSS or Critical Priority]
* **How to Fix It (Remediation):** [Specific, step-by-step action plan]

---
"""

def create_vuln_agent():
    """
    Creates a Gemini-based vulnerability analysis agent.
    """
    try:
        return genai.GenerativeModel("gemini-2.5-flash")
    except:
        # Fallback to another available model
        return genai.GenerativeModel("gemini-2.0-flash")

async def run_analysis(user_input):
    """
    Runs the Gemini agent to analyze vulnerabilities.
    """
    try:
        if not GEMINI_API_KEY:
            return "Error: GEMINI_API_KEY not configured. Check your .env file."
        
        model = create_vuln_agent()
        
        # Convert input to proper format if it's a string representation of list
        if isinstance(user_input, str):
            try:
                # Try to parse as JSON first
                data = json.loads(user_input)
                formatted_input = f"{SYSTEM_PROMPT}\n\nAnalyze these vulnerabilities:\n{json.dumps(data, indent=2)}"
            except:
                # If not JSON, use as-is
                formatted_input = f"{SYSTEM_PROMPT}\n\n{user_input}"
        else:
            formatted_input = f"{SYSTEM_PROMPT}\n\nAnalyze these vulnerabilities:\n{json.dumps(user_input, indent=2)}"
        
        response = model.generate_content(formatted_input)
        return response.text
    except Exception as e:
        return f"Error analyzing vulnerabilities: {str(e)}"

