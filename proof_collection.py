"""
Test Proof Collection for Google Form Submission
This script demonstrates the exact curl commands and responses
"""

import httpx
import os
import json
import time
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

EMAIL = os.getenv("EMAIL")
SECRET = os.getenv("SECRET")
API_URL = "http://127.0.0.1:8000"

print("="*80)
print(" PROOF OF TESTING - FOR SUBMISSION ".center(80))
print("="*80)
print()

# Prepare the payload
payload = {
    "email": EMAIL,
    "secret": SECRET,
    "url": "https://tds-llm-analysis.s-anand.net/demo"
}

# Generate the curl command for submission
curl_command = f'''curl -X POST {API_URL}/run \\
  -H "Content-Type: application/json" \\
  -d '{json.dumps(payload)}'
'''

print("1. TEST COMMAND (Curl equivalent):")
print("-" * 80)
print(curl_command)
print()

# For deployed version (example - replace with actual deployed URL):
deployed_curl = f'''curl -X POST https://your-app.onrender.com/run \\
  -H "Content-Type: application/json" \\
  -d '{{"email": "{EMAIL}", "secret": "{SECRET}", "url": "https://tds-llm-analysis.s-anand.net/demo"}}'
'''

print("For deployed application, use:")
print("-" * 80)
print(deployed_curl)
print()

# Execute the test
print("2. EXECUTING TEST...")
print("-" * 80)
start_time = time.time()
start_timestamp = datetime.now()

print(f"Start Time: {start_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
print()

try:
    resp = httpx.post(f"{API_URL}/run", json=payload, timeout=10.0)
    
    print(f"Status Code: {resp.status_code}")
    print(f"Response: {json.dumps(resp.json(), indent=2)}")
    print()
    
    if resp.status_code == 200:
        print("[SUCCESS] Task initiated successfully!")
        print()
        print("The agent is now running in background and will:")
        print("  1. Visit the quiz URL")
        print("  2. Scrape and analyze the page content")
        print("  3. Generate Python code to solve the problem")
        print("  4. Execute the code and extract the answer")
        print("  5. Submit the answer to the quiz endpoint")
        print("  6. Handle quiz chains (if next URL is provided)")
        print()
        print("NOTE: Check the terminal running 'python run.py' for detailed agent logs")
        print("      showing each step of the autonomous solving process.")
        print()
        
        elapsed = time.time() - start_time
        print(f"Initial Response Time: {elapsed:.2f} seconds")
        print(f"Time Constraint: Must complete within 3 minutes (180 seconds)")
        
    else:
        print(f"[ERROR] Unexpected status code: {resp.status_code}")
        
except Exception as e:
    print(f"[ERROR] Test failed: {e}")

print()
print("="*80)
print(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*80)
