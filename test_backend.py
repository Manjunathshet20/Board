#!/usr/bin/env python3
"""
Test script for the backend API endpoints
Run this after starting the Flask backend server
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_register():
    """Test user registration"""
    print("Testing user registration...")
    
    test_user = {
        "firstName": "John",
        "lastName": "Doe",
        "email": "john.doe@example.com",
        "phone": "+1234567890",
        "company": "Test Company",
        "employees": "11-50",
        "jobLevel": "Manager",
        "jobFunction": "Engineering/IT",
        "country": "United States"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/register", json=test_user)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 201
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_check_email():
    """Test email checking"""
    print("\nTesting email check...")
    
    try:
        # Test with existing email
        response = requests.post(f"{BASE_URL}/api/check-email", json={"email": "john.doe@example.com"})
        print(f"Existing email - Status Code: {response.status_code}")
        print(f"Existing email - Response: {response.json()}")
        
        # Test with non-existing email
        response = requests.post(f"{BASE_URL}/api/check-email", json={"email": "nonexistent@example.com"})
        print(f"Non-existing email - Status Code: {response.status_code}")
        print(f"Non-existing email - Response: {response.json()}")
        
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_login():
    """Test user login"""
    print("\nTesting user login...")
    
    login_data = {
        "email": "john.doe@example.com",
        "password": "Welcom@123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/login", json=login_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("Starting backend API tests...")
    print("=" * 50)
    
    # Run tests
    register_success = test_register()
    check_email_success = test_check_email()
    login_success = test_login()
    
    print("\n" + "=" * 50)
    print("Test Results:")
    print(f"Registration: {'PASS' if register_success else 'FAIL'}")
    print(f"Email Check: {'PASS' if check_email_success else 'FAIL'}")
    print(f"Login: {'PASS' if login_success else 'FAIL'}")
    
    if all([register_success, check_email_success, login_success]):
        print("\n🎉 All tests passed!")
    else:
        print("\n❌ Some tests failed. Check the output above.")

