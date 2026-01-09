#!/usr/bin/env python3
"""
Test script to verify user data retrieval for edit profile
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_get_user_data():
    """Test getting user data by ID"""
    print("Testing user data retrieval...")
    
    try:
        response = requests.get(f"{BASE_URL}/api/user/1")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            user_data = response.json()
            print("User Data Retrieved:")
            print(f"  Name: {user_data.get('first_name')} {user_data.get('last_name')}")
            print(f"  Email: {user_data.get('email')}")
            print(f"  Phone: {user_data.get('phone')}")
            print(f"  Company: {user_data.get('company')}")
            print(f"  Employees: {user_data.get('employees')}")
            print(f"  Job Level: {user_data.get('job_level')}")
            print(f"  Job Function: {user_data.get('job_function')}")
            print(f"  Country: {user_data.get('country')}")
            return True
        else:
            print(f"Error: {response.json()}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing user data retrieval for edit profile...")
    print("=" * 50)
    
    success = test_get_user_data()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ User data retrieval test PASSED!")
        print("The edit profile form will now be populated with current user data from the database.")
    else:
        print("❌ User data retrieval test FAILED!")
        print("Check the backend server and database connection.")

