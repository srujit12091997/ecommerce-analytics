#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path

def create_directory_structure():
    """Create the project directory structure"""
    directories = [
        "backend/app",
        "backend/app/api",
        "backend/app/core",
        "backend/app/models",
        "backend/app/services",
        "backend/tests",
        "frontend/src",
        "frontend/public",
        "docker"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        Path(f"{directory}/__init__.py").touch()

def create_requirements_file():
    """Create requirements.txt with necessary packages"""
    requirements = [
        "fastapi==0.104.1",
        "uvicorn==0.24.0",
        "python-dotenv==1.0.0",
        "sqlalchemy==2.0.23",
        "psycopg2-binary==2.9.9",
        "redis==5.0.1",
        "kafka-python==2.0.2",
        "pytest==7.4.3",
        "httpx==0.25.1",
        "pydantic==2.4.2"
    ]
    
    with open("backend/requirements.txt", "w") as f:
        f.write("\n".join(requirements))

def create_env_file():
    """Create .env file with default configuration"""
    env_vars = [
        "# Database Configuration",
        "DATABASE_URL=postgresql://user:password@localhost:5432/ecommerce_analytics",
        "# Redis Configuration",
        "REDIS_URL=redis://localhost:6379",
        "# Kafka Configuration",
        "KAFKA_BOOTSTRAP_SERVERS=localhost:9092",
        "# API Configuration",
        "API_HOST=0.0.0.0",
        "API_PORT=8000",
        "DEBUG=True"
    ]
    
    with open("backend/.env", "w") as f:
        f.write("\n".join(env_vars))

def setup_virtual_environment():
    """Set up Python virtual environment"""
    subprocess.run([sys.executable, "-m", "venv", "backend/venv"])
    
    # Determine the pip path based on operating system
    if os.name == "nt":  # Windows
        pip_path = "backend/venv/Scripts/pip"
    else:  # Unix/Linux/MacOS
        pip_path = "backend/venv/bin/pip"
    
    # Install requirements
    subprocess.run([pip_path, "install", "-r", "backend/requirements.txt"])

def main():
    """Main setup function"""
    print("Setting up Real-Time E-Commerce Analytics Platform...")
    
    # Create project structure
    print("Creating directory structure...")
    create_directory_structure()
    
    # Create requirements.txt
    print("Creating requirements.txt...")
    create_requirements_file()
    
    # Create .env file
    print("Creating .env file...")
    create_env_file()
    
    # Setup virtual environment
    print("Setting up virtual environment...")
    setup_virtual_environment()
    
    print("\nSetup completed successfully!")
    print("\nNext steps:")
    print("1. Activate your virtual environment:")
    if os.name == "nt":  # Windows
        print("   backend\\venv\\Scripts\\activate")
    else:  # Unix/Linux/MacOS
        print("   source backend/venv/bin/activate")
    print("2. Review and modify the .env file with your configurations")
    print("3. Start implementing the application!")

if __name__ == "__main__":
    main()