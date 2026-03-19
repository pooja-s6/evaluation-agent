"""
Example usage of the AI Agent Evaluation System
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    print("Health Check:")
    print(json.dumps(response.json(), indent=2))
    print()

def test_admin_qb():
    """Test admin question bank generation"""
    print("Admin Question Bank Generation:")
    payload = {
        "count": 3,
        "type": "grammar"
    }
    response = requests.post(f"{BASE_URL}/api/v1/admin/qb", json=payload)
    print(json.dumps(response.json(), indent=2))
    print()

def test_evaluation():
    """Test passage evaluation"""
    print("Passage Evaluation:")
    passage = "The morning sun cast long shadows across the quiet street. Birds sang their daily melodies, and the gentle breeze carried the scent of fresh flowers. Sarah walked slowly, admiring the natural beauty around her. She felt peaceful and content, grateful for this moment of tranquility before the day's demands began."
    
    payload = {
        "passage": passage
    }
    response = requests.post(f"{BASE_URL}/api/v1/evaluation", json=payload)
    print(json.dumps(response.json(), indent=2))
    print()

if __name__ == "__main__":
    print("AI Agent Evaluation System - Test Suite")
    print("=" * 50)
    print()
    
    try:
        test_health()
        test_admin_qb()
        test_evaluation()
        print("All tests completed!")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server.")
        print("Make sure the application is running on http://localhost:8000")
