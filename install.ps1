# Create directories
New-Item -ItemType Directory -Force -Path "agent"
New-Item -ItemType Directory -Force -Path "app"

# Create root files
New-Item -ItemType File -Force -Path "requirements.txt"
New-Item -ItemType File -Force -Path ".env"
New-Item -ItemType File -Force -Path "docker-compose.yml"
New-Item -ItemType File -Force -Path "Dockerfile"
New-Item -ItemType File -Force -Path "ingest_global_data.py"
New-Item -ItemType File -Force -Path "main.py"
New-Item -ItemType File -Force -Path "test_payload.json"

# Create subdirectory files
New-Item -ItemType File -Force -Path "agent/gemini_agent.py"
New-Item -ItemType File -Force -Path "app/mcp_client.py"

Write-Host "✅ Project Structure Created Successfully!" -ForegroundColor Green