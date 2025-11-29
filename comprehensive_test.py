#!/usr/bin/env python3
"""
Comprehensive Test Suite for Quiz Agent Application
Tests all requirements as specified in the project documentation
"""

import httpx
import os
import time
import json
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

EMAIL = os.getenv("EMAIL")
SECRET = os.getenv("SECRET")
API_URL = "http://127.0.0.1:8000"

def print_header(text):
    print(f"\n{'='*80}")
    print(f"{text.center(80)}")
    print(f"{'='*80}\n")

def print_test(test_name, passed, status_code=None, details=""):
    status = "[PASS]" if passed else "[FAIL]"
    print(f"{status} | {test_name}")
    if status_code:
        print(f"       Status Code: {status_code}")
    if details:
        print(f"       Details: {details}")
    print()

def test_1_health_check():
    """Test 1: Health Check Endpoint"""
    print_header("TEST 1: ENDPOINT ACCESSIBILITY AND HEALTH CHECK")
    
    try:
        resp = httpx.get(f"{API_URL}/health", timeout=10.0)
        
        # Check status code
        status_ok = resp.status_code == 200
        
        # Check response body
        body = resp.json()
        body_ok = body.get("status") == "healthy"
        
        passed = status_ok and body_ok
        print_test("Health Check Endpoint", passed, resp.status_code, 
                   f"Response: {body}")
        
        return passed
    except Exception as e:
        print_test("Health Check Endpoint", False, details=str(e))
        return False

def test_2_valid_request():
    """Test 2a: Valid Request (Correct JSON, Correct Secret)"""
    print_header("TEST 2a: VALID REQUEST WITH CORRECT CREDENTIALS")
    
    payload = {
        "email": EMAIL,
        "secret": SECRET,
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload, timeout=10.0)
        
        passed = resp.status_code == 200
        print_test("Valid Request Test", passed, resp.status_code,
                   f"Response: {resp.json()}")
        
        # Display curl equivalent
        print("Equivalent curl command:")
        curl_cmd = f"""curl -X POST {API_URL}/run \\
  -H "Content-Type: application/json" \\
  -d '{json.dumps(payload, indent=2)}'"""
        print(curl_cmd)
        print()
        
        return passed
    except Exception as e:
        print_test("Valid Request Test", False, details=str(e))
        return False

def test_3_invalid_secret():
    """Test 2b: Invalid Secret (Correct JSON, Wrong Secret)"""
    print_header("TEST 2b: INVALID SECRET TEST")
    
    payload = {
        "email": EMAIL,
        "secret": "WRONG_SECRET_12345",
        "url": "https://example.com"
    }
    
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload, timeout=10.0)
        
        # Should return 403 Forbidden
        passed = resp.status_code == 403
        print_test("Invalid Secret Test", passed, resp.status_code,
                   f"Expected 403, Got {resp.status_code}")
        
        return passed
    except Exception as e:
        print_test("Invalid Secret Test", False, details=str(e))
        return False

def test_4_invalid_json():
    """Test 2c: Invalid JSON (Malformed Payload)"""
    print_header("TEST 2c: INVALID JSON (MALFORMED PAYLOAD)")
    
    # Missing required 'url' field
    payload = {
        "email": EMAIL,
        "secret": SECRET
        # 'url' is missing
    }
    
    try:
        resp = httpx.post(f"{API_URL}/run", json=payload, timeout=10.0)
        
        # Should return 400 Bad Request
        passed = resp.status_code == 400
        print_test("Invalid JSON Test", passed, resp.status_code,
                   f"Expected 400, Got {resp.status_code}")
        
        return passed
    except Exception as e:
        print_test("Invalid JSON Test", False, details=str(e))
        return False

def test_5_functional_demo():
    """Test 3: Functional Test with Demo URL"""
    print_header("TEST 3: FUNCTIONAL TEST WITH DEMO URL")
    
    payload = {
        "email": EMAIL,
        "secret": SECRET,
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    
    print("Starting functional test...")
    print(f"Demo URL: {payload['url']}\n")
    
    try:
        # Record start time
        start_time = time.time()
        
        # Send request
        resp = httpx.post(f"{API_URL}/run", json=payload, timeout=10.0)
        
        # Check immediate response
        immediate_ok = resp.status_code == 200
        print_test("Immediate Response (HTTP 200)", immediate_ok, resp.status_code,
                   f"Response: {resp.json()}")
        
        if immediate_ok:
            print(">>> Agent is now running in background...")
            print(">>> Monitor the terminal running 'python run.py' for agent logs")
            print(">>> The agent should:")
            print("   1. Visit the quiz URL")
            print("   2. Scrape and analyze the page")
            print("   3. Generate and execute code")
            print("   4. Submit the answer")
            print("   5. Handle quiz chains if present")
            print()
            
            elapsed = time.time() - start_time
            print(f"Test initiated in {elapsed:.2f} seconds")
            print("NOTE: Full completion should occur within 3 minutes\n")
        
        return immediate_ok
        
    except Exception as e:
        print_test("Functional Demo Test", False, details=str(e))
        return False

def main():
    """Run all tests"""
    print(f"\n{'*'*80}")
    print(f"COMPREHENSIVE TESTING SUITE - QUIZ AGENT APPLICATION".center(80))
    print(f"{'*'*80}")
    print(f"\nTest started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    results = []
    
    # Run all tests
    results.append(("Health Check", test_1_health_check()))
    results.append(("Valid Request (HTTP 200)", test_2_valid_request()))
    results.append(("Invalid Secret (HTTP 403)", test_3_invalid_secret()))
    results.append(("Invalid JSON (HTTP 400)", test_4_invalid_json()))
    results.append(("Functional Demo", test_5_functional_demo()))
    
    # Summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} | {test_name}")
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("SUCCESS: ALL TESTS PASSED! Application is ready for deployment.\n")
    else:
        print("WARNING: Some tests failed. Please review and fix issues.\n")
    
    print(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
