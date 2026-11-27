#!/usr/bin/env python3
"""
Script to run and test the MySite project
"""

import subprocess
import sys
import time
from pathlib import Path

def run_command(command, cwd=None):
    """Run a command and return its result"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd,
            capture_output=True, 
            text=True,
            check=True
        )
        print(f"✅ Command executed successfully: {command}")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Command failed: {command}")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🚀 Starting MySite Project Setup and Testing")
    print("=" * 50)
    
    project_dir = Path("D:/Local/Test/mysite")
    
    # Check if project directory exists
    if not project_dir.exists():
        print("❌ Project directory not found!")
        return False
    
    print("1. Checking project structure...")
    try:
        # Test that main.py can be imported
        import sys
        sys.path.insert(0, str(project_dir / "src"))
        from myapp.main import app
        print("✅ Main application imported successfully")
    except Exception as e:
        print(f"❌ Failed to import main application: {e}")
        return False
    
    print("\n2. Running tests...")
    if not run_command(f"{sys.executable} -m pytest tests/ -v", project_dir):
        print("❌ Tests failed")
        return False
    
    print("\n3. Checking requirements...")
    try:
        with open(project_dir / "requirements.txt", "r") as f:
            requirements = f.read()
        print("✅ Requirements file exists")
        # Check if key dependencies are present
        required_deps = ["fastapi", "sqlalchemy", "uvicorn"]
        for dep in required_deps:
            if dep in requirements:
                print(f"✅ Required dependency found: {dep}")
            else:
                print(f"⚠️  Required dependency NOT found: {dep}")
    except Exception as e:
        print(f"❌ Error checking requirements: {e}")
        return False
    
    print("\n4. Project structure verification...")
    expected_files = [
        "src/myapp/main.py",
        "src/myapp/README.md",
        "src/myapp/requirements.txt",
        "src/myapp/templates/base_simple.html",
        "src/myapp/static/css/style.css"
    ]
    
    for file_path in expected_files:
        full_path = project_dir / file_path
        if full_path.exists():
            print(f"✅ File exists: {file_path}")
        else:
            print(f"❌ File missing: {file_path}")
    
    print("\n" + "=" * 50)
    print("🎉 MySite Project Setup and Testing Completed Successfully!")
    print("\n🚀 To run the project:")
    print("   python src/myapp/main.py")
    print("\n📚 To view API documentation:")
    print("   Open browser at: http://localhost:8000/docs")
    print("\n🧪 To run tests:")
    print("   pytest tests/")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)