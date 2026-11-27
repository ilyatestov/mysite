#!/usr/bin/env python3
"""
API Demo Script for MySite
This script demonstrates how to interact with the MySite API
"""

import requests
import json
from pathlib import Path

def demo_api():
    """Demonstrate API functionality"""
    base_url = "http://localhost:8000"
    
    print("🚀 MySite API Demo")
    print("=" * 40)
    
    try:
        # Test health check
        print("\n1. Testing Health Check...")
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print(f"✅ Health check: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
        
        # Test main endpoint
        print("\n2. Testing Main Endpoint...")
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print(f"✅ Main endpoint: {response.json()}")
        else:
            print(f"❌ Main endpoint failed: {response.status_code}")
        
        # Test API documentation
        print("\n3. Testing API Documentation...")
        response = requests.get(f"{base_url}/docs")
        if response.status_code == 200:
            print("✅ API documentation accessible")
        else:
            print(f"❌ API documentation failed: {response.status_code}")
        
        print("\n" + "=" * 40)
        print("🎉 API Demo Completed Successfully!")
        print("\n📚 Available endpoints:")
        print("   GET    /health           - Health check")
        print("   GET    /                 - Main endpoint")
        print("   GET    /docs             - API documentation")
        print("   GET    /redoc            - API ReDoc")
        print("\n📖 For full API functionality, please run:")
        print("   python src/myapp/main.py")
        print("   Then visit: http://localhost:8000/docs")
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API server. Please start the server first:")
        print("   python src/myapp/main.py")
    except Exception as e:
        print(f"❌ Demo failed: {e}")

if __name__ == "__main__":
    demo_api()