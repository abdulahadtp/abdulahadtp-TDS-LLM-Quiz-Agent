import httpx
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL")
SECRET = os.getenv("SECRET")
API_URL = "http://localhost:8000"

def test_health():
    print("Testing health endpoint...")
    try:
        resp = httpx.get(f"{API_URL}/health")
        print(f"Health Status: {resp.status_code}")
        print(f"Response: {resp.json()}")
    except Exception as e:
        print(f"Health check failed: {e}")

def test_run_task():
    print("\nTesting run task endpoint...")
    payload = {
        "email": EMAIL,
        "secret": SECRET,
        "url": "https://tds-llm-analysis.s-anand.net/demo" # Demo URL from context
    }
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload)
        print(f"Run Status: {resp.status_code}")
        print(f"Response: {resp.json()}")
    except Exception as e:
        print(f"Run task failed: {e}")

if __name__ == "__main__":
    test_health()
    test_run_task()
