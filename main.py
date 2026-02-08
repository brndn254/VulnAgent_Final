from fastapi import FastAPI
from pydantic import BaseModel
from agent.letta_agent import run_analysis
import asyncio

app = FastAPI()

class VulnRequest(BaseModel):
    data: list  # Accepts a list of vulnerabilities

@app.post("/run")
async def run_remediation(request: VulnRequest):
    """
    The main endpoint specified in the training plan[cite: 47].
    Accepts raw vulnerability data and returns the brief.
    """
    # Convert list to string for the LLM
    input_str = str(request.data)
    
    # Run the Letta Agent
    report = await run_analysis(input_str)
    
    return {"remediation_brief": report}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Vulnerability Remediation Assistant"}

@app.get("/version")
def version_check():
    return {"version": "1.0.0-letta-mcp"}