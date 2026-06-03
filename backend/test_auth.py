import sys
import os
from pathlib import Path
from fastapi.testclient import TestClient

# Import main app
from main import app

client = TestClient(app)

def test_login_success():
    print("Testing valid login...")
    response = client.post(
        "/auth/login",
        data={"username": "admin", "password": "12345"}
    )
    print("Status:", response.status_code)
    print("Response JSON:", response.json())
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    assert "access_token" in response.json(), "access_token missing in response"
    print("Valid login test passed!\n")

def test_login_failure():
    print("Testing invalid login...")
    response = client.post(
        "/auth/login",
        data={"username": "admin", "password": "wrongpassword"}
    )
    print("Status:", response.status_code)
    print("Response JSON:", response.json())
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"
    print("Invalid login test passed!\n")

if __name__ == "__main__":
    try:
        test_login_success()
        test_login_failure()
        print("All tests completed successfully!")
    except AssertionError as e:
        print("Test failed due to assertion error:", e)
    except Exception as e:
        print("Test failed with exception:", e)
