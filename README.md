# Vulnerability Remediation Assistant (VulnAgent)

**Author:** Brandon Adam Gikandi
**Role:** AI Agent Platform Engineer (Intern)
**Project Status:** MVP Complete 

## 📖 Project Overview
The **Vulnerability Remediation Assistant** is an internal AI agent designed to help security teams quickly understand vulnerabilities and manage remediation.

It accepts raw vulnerability scan data (JSON), enriches it with threat intelligence (CISA Known Exploited/EPSS) via a local tool, and uses a Large Language Model (Gemini 2.5) to generate a standardized, actionable remediation brief.

### 🏗 Architecture
* **API Layer:** FastAPI (Python)
* **Agent Brain:** Google Gemini 2.5 (Flash/Pro) with "Letta-style" memory & Persona.
* **Tool Layer (MCP):** MongoDB-based threat intelligence lookup (CISA KEV & EPSS).
* **Infrastructure:** Docker & Docker Compose (Microservices).

---

## 🚀 Quick Start (The "One-Command" Launch)

### Prerequisites
* Docker Desktop installed and running.
* A Google Gemini API Key.

### Installation
1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd VulnAgent_Final
    ```

2.  **Configure Environment:**
    Create a `.env` file in the root directory:
    ```env
    GEMINI_API_KEY=AIzaSyA8c2FJGSzVrbHxoJIECDATCNobh1YzGow
    MONGO_URI=mongodb://mongo:27017/
    ```

3.  **Launch the Stack:**
    ```bash
    docker-compose up --build -d
    ```
    *Wait ~30 seconds for the database and agent to initialize.*

4.  **Ingest Threat Intelligence:**
    Load the latest CISA Known Exploited data into the local database:
    ```bash
    docker exec vuln_agent python ingest_global_data.py
    ```

---

## ⚡ API Usage & Demo

The agent exposes a REST API on **Port 8001**.

### 1. Health Check
Verify the system is online.
```bash
curl http://localhost:8001/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "Vulnerability Remediation Assistant"
}
```

### 2. Version Check
Check the API version.
```bash
curl http://localhost:8001/version
```

**Response:**
```json
{
  "version": "1.0.0-letta-mcp"
}
```

### 3. Submit Vulnerabilities (Single Host)
Submit a list of vulnerabilities affecting a single IP address for analysis.

```bash
curl -X POST http://localhost:8001/run \
  -H "Content-Type: application/json" \
  -d @input_single.json
```

**Example Request (input_single.json):**
```json
{
  "data": [
    {
      "CVE_ID": "CVE-2017-0144",
      "Affected Device": {"ip": "192.168.1.50"},
      "Description": "EternalBlue SMB Remote Code Execution"
    },
    {
      "CVE_ID": "CVE-2021-44228",
      "Affected Device": {"ip": "192.168.1.50"},
      "Description": "Log4Shell Remote Code Execution"
    }
  ]
}
```

**Response:**
```json
{
  "remediation_brief": "### 🛡️ CVE-2017-0144: EternalBlue...\n\n**The \"Simple\" Explanation (Feynman):** This vulnerability is like leaving the main door of your house (your computer's OS) wide open...\n\n**The \"Technical\" Reality:**\n- **Affected Asset:** 192.168.1.50\n- **Severity:** CVSS v3.0: 8.1 (HIGH)\n- **Threat Context:** EPSS: 0.97899 - **CRITICAL PRIORITY** (Known Exploited by CISA)\n\n**How to Fix It:**\n1. Apply Security Patches (MS17-010)...\n..."
}
```

### 4. Submit Vulnerabilities (Bulk / Multi-Host)
Submit vulnerabilities affecting multiple hosts.

```bash
curl -X POST http://localhost:8001/run \
  -H "Content-Type: application/json" \
  -d @input_bulk.json
```

**Example Request (input_bulk.json):**
```json
{
  "data": [
    {
      "CVE_ID": "CVE-2016-8745",
      "Name": "Apache Tomcat Information Disclosure",
      "Affected Device": {
        "ip": "192.168.1.174",
        "operatingSystem": "Microsoft Windows"
      },
      "Affected Port": 8080
    },
    {
      "CVE_ID": "CVE-2017-5638",
      "Name": "Apache Struts 2 RCE",
      "Affected Device": {"ip": "10.0.0.15"},
      "Affected Port": 443
    }
  ]
}
```

---

## 📊 Output Format: The Feynman Technique

The agent uses the **Feynman Technique** to explain vulnerabilities in human-friendly language, not robotic jargon.

### Example Output:

```
### 🛡️ CVE-2021-44228: Log4Shell Remote Code Execution

* **The "Simple" Explanation (Feynman):** 
Think of a very helpful, but naive, smart speaker in your house that always writes down 
everything you say into a logbook. The vulnerability is that an attacker can trick the 
speaker into "fetching" a malicious set of instructions from the internet, and because 
the speaker is designed to execute whatever it "fetches," the attacker can then make it 
do anything they want.

* **The "Technical" Reality:**
  * **Affected Asset:** 192.168.1.50
  * **Severity:** CVSS v3.1: 10.0 (CRITICAL)
  * **Threat Context:** EPSS: 0.99221 - **CRITICAL PRIORITY** (Known Exploited by CISA)

* **How to Fix It (Remediation):**
  1. Immediately upgrade all applications using Log4j to version 2.17.1 or higher.
  2. If immediate update isn't possible, set `log4j2.formatMsgNoLookups=true`.
  3. Identify all apps in your environment that utilize Log4j library.
```

---

## 🔧 Runbook: Common Operations

### Scenario 1: Daily Security Briefing (5 Vulns, 1 Host)
```bash
# Run the single-host analysis
$response = Invoke-RestMethod -Uri "http://localhost:8001/run" \
  -Method Post \
  -ContentType "application/json" \
  -Body (Get-Content input_single.json -Raw)

# Display the brief
$response.remediation_brief
```

### Scenario 2: Multi-Site Assessment (2+ Hosts)
```bash
# Run the bulk analysis
$response = Invoke-RestMethod -Uri "http://localhost:8001/run" \
  -Method Post \
  -ContentType "application/json" \
  -Body (Get-Content input_bulk.json -Raw)

# Display the brief
$response.remediation_brief
```

### Scenario 3: Save Reports to Compliance Folder
```bash
# Single-host report
$response = Invoke-RestMethod -Uri "http://localhost:8001/run" \
  -Method Post \
  -ContentType "application/json" \
  -Body (Get-Content input_single.json -Raw)
$response.remediation_brief | Out-File -FilePath "report/remediation_brief_single" -Encoding UTF8

# Bulk report
$response = Invoke-RestMethod -Uri "http://localhost:8001/run" \
  -Method Post \
  -ContentType "application/json" \
  -Body (Get-Content input_bulk.json -Raw)
$response.remediation_brief | Out-File -FilePath "report/remediation_brief_bulk" -Encoding UTF8
```

### Scenario 4: Stop & Restart the Stack
```bash
# Stop all containers
docker-compose down

# Restart with fresh build
docker-compose up --build -d

# Verify health
curl http://localhost:8001/health
```

### Scenario 5: View Live Logs
```bash
# Follow the API logs in real-time
docker logs -f vuln_agent

# View MongoDB logs
docker logs -f vuln_mongo
```

---

## 📁 Project Structure

```
VulnAgent_Final/
├── docker-compose.yml          # Orchestrates MongoDB + API
├── Dockerfile                  # Builds the Python API image
├── requirements.txt            # Python dependencies
├── .env                        # API keys & config (DO NOT COMMIT)
├── main.py                     # FastAPI entry point
├── ingest_global_data.py       # Loads CISA data into MongoDB
├── mcp_server.py               # MCP tool for threat intelligence
├── agent/
│   ├── letta_agent.py          # Gemini-based agent with Feynman Technique
│   └── __pycache__/
├── app/
│   ├── mcp_client.py           # Client for tool communication
│   └── __pycache__/
├── input_single.json           # Test data (1 IP, 5 vulns)
├── input_bulk.json             # Test data (2 IPs, 2 vulns)
├── report/                     # Output folder for briefs
│   ├── remediation_brief_single
│   └── remediation_brief_bulk
└── README.md                   # This file
```

---

## 🎓 Key Technical Decisions

1. **Feynman Technique in Prompt:**
   - Instead of robotic CVE descriptions, the agent explains vulnerabilities with **real-world analogies**.
   - Example: "EternalBlue is like leaving your house door wide open" instead of "CVE-2017-0144 – SMB RCE."

2. **Gemini 2.5 (Not GPT-4):**
   - Cost-effective for an internal security tool.
   - Supports structured output & better compliance with instructions.
   - Latency ~3-5 seconds per analysis.

3. **Local MongoDB for Threat Intelligence:**
   - Avoids external API calls, increasing speed & reliability.
   - Pre-loads CISA Known Exploited Vulnerabilities (KEV) and EPSS scores.
   - Can be updated offline with `ingest_global_data.py`.

4. **Docker for Portability:**
   - Run on any machine with Docker Desktop (Windows, Mac, Linux).
   - Stack initializes in ~30 seconds.
   - No local Python/Node.js setup required.

---

## 🐛 Troubleshooting

### Issue: "Connection refused" on port 8001
**Solution:** Ensure Docker containers are running.
```bash
docker ps
docker-compose up --build -d
```

### Issue: "GEMINI_API_KEY not configured"
**Solution:** Add your key to `.env`:
```env
GEMINI_API_KEY=AIzaSyA8c2FJGSzVrbHxoJIECDATCNobh1YzGow
```

### Issue: Gemini returns "404 models/gemini-1.5-flash not found"
**Solution:** The API likely only supports `gemini-2.5-flash` or `gemini-2.0-flash`. The agent auto-detects the correct model.

### Issue: MongoDB connection timeout
**Solution:** Make sure the MongoDB container has started (~10 seconds delay). If it still fails, restart:
```bash
docker-compose restart mongo
```

---

## 📈 Future Enhancements (Level 3+)

- [ ] Integration with Slack for automated daily briefs.
- [ ] Dashboard for tracking remediation progress.
- [ ] ML-based prioritization of vulnerabilities by organizational risk.
- [ ] Multi-language support for global teams.
- [ ] PostgreSQL back-end for audit logs.

---

## 📞 Support & Questions

For questions about this project, contact:
- **Email:** brandonadams2043@gmail.com
- **Slack:** @Brandon (VulnAgent Channel)
- **GitHub Issues:** [Link to repo]

---

## 📜 License

Internal Use Only. Do not distribute without prior approval from the Security Engineering team.

---

**Last Updated:** February 8, 2026
**Version:** 1.0.0-letta-mcp
