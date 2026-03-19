"""
Test script for AI Agent Evaluation System API
Tests admin and evaluation endpoints
"""
import requests
import json

# Base URL
BASE_URL = "http://localhost:8000"

print("=" * 60)
print("TESTING AI AGENT EVALUATION SYSTEM API")
print("=" * 60)


def test_admin_grammar():
    """Test generate grammar questions endpoint"""
    print("\n1. Testing Grammar Question Generation...")
    url = f"{BASE_URL}/api/v1/admin/qb/grammar"
    payload = {
        "count": 3,
        "topic": "Tenses",
        "difficulty": "intermediate"
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"ERROR: {e}")


def test_admin_passage():
    """Test generate passage endpoint"""
    print("\n2. Testing Passage Generation...")
    url = f"{BASE_URL}/api/v1/admin/qb/passage"
    payload = {
        "count": 2,
        "topic": "Science",
        "difficulty": "beginner"
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"ERROR: {e}")


def test_evaluation():
    """Test evaluation endpoint"""
    print("\n3. Testing Evaluation API...")
    url = f"{BASE_URL}/api/v1/evaluation"
    payload = {
        "passage": "Paris is the capital of France. It is beautiful.",
        "include_all": True
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"ERROR: {e}")


def test_health():
    """Test health check endpoint"""
    print("\n4. Testing Health Check...")
    url = f"{BASE_URL}/health"
    
    try:
        response = requests.get(url)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"ERROR: {e}")


def test_root():
    """Test root endpoint"""
    print("\n5. Testing Root Endpoint...")
    url = f"{BASE_URL}/"
    
    try:
        response = requests.get(url)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"ERROR: {e}")


if __name__ == "__main__":
    print(f"Base URL: {BASE_URL}")
    print("Make sure the API is running on http://localhost:8000\n")
    
    test_health()
    test_root()
    test_admin_grammar()
    test_admin_passage()
    test_evaluation()
    
    print("\n" + "=" * 60)
    print("Testing Complete")
    print("=" * 60)
