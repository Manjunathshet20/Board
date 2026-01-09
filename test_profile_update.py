#!/usr/bin/env python3
"""
Test script for profile update and password change endpoints
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_update_profile():
    """Test profile update"""
    print("Testing profile update...")
    
    update_data = {
        "userId": 1,  # Use existing user ID
        "firstName": "John",
        "lastName": "Smith",  # Changed from Doe to Smith
        "email": "john.smith@example.com",  # Changed email
        "phone": "+1234567890",
        "company": "Updated Company",
        "employees": "51-200",
        "jobLevel": "Director",
        "jobFunction": "Product",
        "country": "Canada"
    }
    
    try:
        response = requests.put(f"{BASE_URL}/api/update-profile", json=update_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_change_password():
    """Test password change"""
    print("\nTesting password change...")
    
    password_data = {
        "userId": 1,
        "currentPassword": "Welcom@123",
        "newPassword": "NewPassword123"
    }
    
    try:
        response = requests.put(f"{BASE_URL}/api/change-password", json=password_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("Starting profile update tests...")
    print("=" * 50)
    
    # Run tests
    update_success = test_update_profile()
    password_success = test_change_password()
    
    print("\n" + "=" * 50)
    print("Test Results:")
    print(f"Profile Update: {'PASS' if update_success else 'FAIL'}")
    print(f"Password Change: {'PASS' if password_success else 'FAIL'}")
    
    if all([update_success, password_success]):
        print("\n🎉 All profile tests passed!")
    else:
        print("\n❌ Some tests failed. Check the output above.")

