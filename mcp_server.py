from mcp.server.fastmcp import FastMCP
from pymongo import MongoClient
import os

# Initialize the MCP Server
mcp = FastMCP("VulnTools")

# Connect to Mongo
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
client = MongoClient(MONGO_URI)
db = client["vuln_db"]
collection = db["cve_data"]

@mcp.tool()
def lookup_cve_intelligence(cve_id: str) -> str:
    """
    Look up a CVE in the local database to find CISA Known Exploited status
    and EPSS scores. Returns a JSON string of the threat data.
    """
    record = collection.find_one({"cveID": cve_id}, {"_id": 0})
    if record:
        return str(record)
    return f"No CISA/EPSS data found for {cve_id}. Proceed with standard analysis."

if __name__ == "__main__":
    # Run the MCP server
    mcp.run()
