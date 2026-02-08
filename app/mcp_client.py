import os
from pymongo import MongoClient

# Connect to Mongo (uses the service name 'mongo' from docker-compose)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
client = MongoClient(MONGO_URI)
db = client["vuln_db"]
collection = db["cve_data"]

def lookup_cve(cve_id: str):
    """
    Searches the local database for a CVE to find its EPSS score 
    and CISA Known Exploited status.
    """
    record = collection.find_one({"cveID": cve_id}, {"_id": 0})
    if record:
        return str(record)
    return "No additional threat intelligence found for this CVE."