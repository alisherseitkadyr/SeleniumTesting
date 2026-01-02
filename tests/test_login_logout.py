import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.saucedemo_login_page import SauceDemoLoginPage
from config import Config

@pytest.fixture
def driver():
    """Setup WebDriver"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    
    yield driver
    
    driver.quit()

@allure.feature("Login and Logout Functionality")
class TestLoginLogout:
    
    @allure.title("Test Valid Login")
    @allure.description("Test successful login with valid credentials")
    def test_valid_login_logout(self, driver):
        """Test successful login and logout"""
        
        login_page = SauceDemoLoginPage(driver)
        
        # Step 1: Load page
        with allure.step("Navigate to login page"):
            login_page.load_page()
            login_page.take_screenshot("login_page")
        
        # Step 2: Login with valid credentials
        with allure.step(f"Login with valid credentials: {Config.VALID_USERNAME}"):
            login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
            login_page.take_screenshot("after_login")
        
        # Step 3: Verify login success
        with allure.step("Verify login is successful"):
            assert login_page.is_login_successful(), "Login failed - Products page not displayed"
            
            # Using XPath checkpoint
            allure.attach("Login successful - User redirected to products page", 
                         name="Login Status", 
                         attachment_type=allure.attachment_type.TEXT)
        
        # Step 4: Logout
        with allure.step("Logout from application"):
            login_page.logout()
            login_page.take_screenshot("after_logout")
        
        # Step 5: Verify logout success
        with allure.step("Verify logout is successful"):
            assert login_page.is_logout_successful(), "Logout failed - Login button not visible"
            
            # Using CSS Selector checkpoint
            allure.attach("Logout successful - User redirected to login page", 
                         name="Logout Status", 
                         attachment_type=allure.attachment_type.TEXT)
        
        print("✓ Valid login/logout test completed successfully")
    
    @allure.title("Test Invalid Login")
    @allure.description("Test login with invalid credentials")
    def test_invalid_login(self, driver):
        """Test login with invalid credentials"""
        
        login_page = SauceDemoLoginPage(driver)
        
        # Step 1: Load page
        with allure.step("Navigate to login page"):
            login_page.load_page()
        
        # Step 2: Login with invalid credentials
        with allure.step(f"Login with invalid credentials"):
            login_page.login(Config.INVALID_USERNAME, Config.INVALID_PASSWORD)
            login_page.take_screenshot("invalid_login_attempt")
        
        # Step 3: Verify error message
        with allure.step("Verify error message is displayed"):
            error_message = login_page.get_error_message()
            assert "Username and password do not match" in error_message, \
                f"Expected error message not found. Got: {error_message}"
            
            allure.attach(f"Error message: {error_message}", 
                         name="Error Message", 
                         attachment_type=allure.attachment_type.TEXT)
        
        print("✓ Invalid login test completed successfully")