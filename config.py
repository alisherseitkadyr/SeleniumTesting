import os
from datetime import datetime

class Config:
    # Base URLs
    GOOGLE_URL = "https://www.google.com"
    SAUCEDEMO_URL = "https://www.saucedemo.com"
    PHP_TRAVELS_URL = "https://phptravels.net/"
    
    # Test data
    SEARCH_TERM = "Selenium WebDriver Python"
    VALID_USERNAME = "standard_user"
    VALID_PASSWORD = "secret_sauce"
    INVALID_USERNAME = "invalid_user"
    INVALID_PASSWORD = "invalid_pass"
    
    # Flight booking test data
    FROM_CITY = "New York"
    TO_CITY = "London"
    
    # Screenshot directory
    SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "screenshots")
    
    # Timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    
    @staticmethod
    def get_timestamp():
        return datetime.now().strftime("%Y%m%d_%H%M%S")