#!/usr/bin/env python3
"""
Main test runner for Selenium WebDriver assignment
Author: Seitkadyr Alisher
"""

import pytest
import sys
import os
from datetime import datetime

def run_tests():
    """Run all tests with different options"""
    
    print("=" * 60)
    print("SELENIUM WEBDRIVER ASSIGNMENT - Seitkadyr Alisher")
    print("=" * 60)
    
    # Create results directory
    results_dir = os.path.join(os.path.dirname(__file__), "results")
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Test options
    options = {
        "1": "Run all tests",
        "2": "Run search functionality tests only",
        "3": "Run login/logout tests only",
        "4": "Run flight booking tests only",
        "5": "Run tests with HTML report",
        "6": "Run tests with Allure report",
        "7": "Exit"
    }
    
    while True:
        print("\nSelect an option:")
        for key, value in options.items():
            print(f"  {key}. {value}")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            print("\nRunning all tests...")
            pytest.main([
                "-v",
                "--tb=short",
                f"--html={results_dir}/test_report_{timestamp}.html",
                "--self-contained-html"
            ])
        
        elif choice == "2":
            print("\nRunning search functionality tests...")
            pytest.main([
                "-v",
                "tests/test_search.py",
                f"--html={results_dir}/search_test_{timestamp}.html",
                "--self-contained-html"
            ])
        
        elif choice == "3":
            print("\nRunning login/logout tests...")
            pytest.main([
                "-v",
                "tests/test_login_logout.py",
                f"--html={results_dir}/login_test_{timestamp}.html",
                "--self-contained-html"
            ])
        
        elif choice == "4":
            print("\nRunning flight booking tests...")
            pytest.main([
                "-v",
                "tests/test_flight_booking.py",
                f"--html={results_dir}/flight_test_{timestamp}.html",
                "--self-contained-html"
            ])
        
        elif choice == "5":
            print("\nRunning all tests with HTML report...")
            pytest.main([
                "-v",
                f"--html={results_dir}/full_report_{timestamp}.html",
                "--self-contained-html"
            ])
            print(f"\nHTML report generated: {results_dir}/full_report_{timestamp}.html")
        
        elif choice == "6":
            print("\nRunning tests with Allure report...")
            pytest.main([
                "-v",
                "--alluredir", f"{results_dir}/allure_{timestamp}"
            ])
            print(f"\nAllure results generated. Run: allure serve {results_dir}/allure_{timestamp}")
        
        elif choice == "7":
            print("\nExiting... Goodbye!")
            sys.exit(0)
        
        else:
            print("\nInvalid choice. Please try again.")
        
        continue_running = input("\nRun another test? (y/n): ").strip().lower()
        if continue_running != 'y':
            print("\nThank you for using Seitkadyr Alisher Test Suite!")
            break

if __name__ == "__main__":
    run_tests()