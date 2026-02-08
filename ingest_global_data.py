import requests
import pymongo
import os

# Connect to Mongo
client = pymongo.MongoClient("mongodb://mongo:27017/")
db = client["vuln_db"]
collection = db["cve_data"]

def ingest_cisa():
    print("Downloading CISA Known Exploited Vulnerabilities...")
    url = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        vulnerabilities = data.get("vulnerabilities", [])
        
        # Prepare for bulk write
        operations = []
        for vuln in vulnerabilities:
            # Add a flag for easy lookup
            vuln["is_cisa_exploited"] = True
            operations.append(
                pymongo.UpdateOne(
                    {"cveID": vuln["cveID"]}, 
                    {"$set": vuln}, 
                    upsert=True
                )
            )
        
        if operations:
            result = collection.bulk_write(operations)
            print(f"Success! Upserted {result.upserted_count} and modified {result.modified_count} records.")
    else:
        print("Failed to download CISA data.")

if __name__ == "__main__":
    ingest_cisa()