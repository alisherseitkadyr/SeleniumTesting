#!/bin/bash
# setup.sh - Setup script for Selenium Assignment

echo "Setting up Selenium WebDriver automation project..."

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing required packages..."
pip install --upgrade pip
pip install pytest==7.4.3
pip install selenium==4.15.0
pip install webdriver-manager==4.0.1
pip install pytest-html==4.1.1
pip install allure-pytest==2.13.2

# Create requirements.txt
echo "Creating requirements.txt..."
pip freeze > requirements.txt

# Create project structure
echo "Creating project structure..."
mkdir -p pages tests locators utils screenshots results

# Create empty __init__.py files
touch pages/__init__.py tests/__init__.py locators/__init__.py utils/__init__.py

echo "Setup complete! Activate virtual environment with: source venv/bin/activate"