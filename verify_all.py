import httpx
import os
import time
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL")
SECRET = os.getenv("SECRET")
API_URL = "http://127.0.0.1:8000"

def print_result(test_name, success, details=""):
    status = "PASS" if success else "FAIL"
    print(f"[{status}] {test_name}")
    if details:
        print(f"  Details: {details}")

def test_health():
    try:
        resp = httpx.get(f"{API_URL}/health")
        success = resp.status_code == 200 and resp.json().get("status") == "healthy"
        print_result("Health Check", success, f"Status: {resp.status_code}, Body: {resp.text}")
    except Exception as e:
        print_result("Health Check", False, str(e))

def test_invalid_secret():
    payload = {
        "email": EMAIL,
        "secret": "WRONG_SECRET",
        "url": "https://example.com"
    }
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload)
        success = resp.status_code == 403
        print_result("Invalid Secret Test", success, f"Expected 403, Got: {resp.status_code}")
    except Exception as e:
        print_result("Invalid Secret Test", False, str(e))

def test_invalid_json():
    # Sending malformed JSON (missing required field 'url')
    payload = {
        "email": EMAIL,
        "secret": SECRET
        # Missing URL
    }
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload)
        # Requirement says 400. FastAPI default is 422, but we added a handler for 400.
        success = resp.status_code == 400
        print_result("Invalid JSON Test", success, f"Expected 400, Got: {resp.status_code}")
    except Exception as e:
        print_result("Invalid JSON Test", False, str(e))

def test_demo_run():
    print("\nStarting Functional Test with Demo URL...")
    payload = {
        "email": EMAIL,
        "secret": SECRET,
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload)
        success = resp.status_code == 200
        print_result("Demo Run Initiation", success, f"Status: {resp.status_code}, Body: {resp.text}")
        
        if success:
            print("\n>>> IMPORTANT: The agent is now running in the background.")
            print(">>> Please check the terminal running 'uvicorn' to see the agent's progress.")
            print(">>> It should scrape the page, generate code, and submit the answer.")
    except Exception as e:
        print_result("Demo Run Initiation", False, str(e))

if __name__ == "__main__":
    print("Running Verification Suite...\n")
    test_health()
    test_invalid_secret()
    test_invalid_json()
    test_demo_run()
