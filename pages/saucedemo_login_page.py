from pages.base_page import BasePage
from locators.saucedemo_locators import SauceDemoLocators
from config import Config

class SauceDemoLoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    def load_page(self):
        """Navigate to SauceDemo"""
        self.driver.get(Config.SAUCEDEMO_URL)
    
    def login(self, username, password):
        """Login with credentials"""
        # Using ID locators
        self.send_keys(SauceDemoLocators.USERNAME_INPUT, username)
        self.send_keys(SauceDemoLocators.PASSWORD_INPUT, password)
        self.click_element(SauceDemoLocators.LOGIN_BUTTON)
    
    def get_error_message(self):
        """Get error message text"""
        # Using CSS Selector
        return self.get_text(SauceDemoLocators.ERROR_MESSAGE)
    
    def is_login_successful(self):
        """Check if login was successful"""
        # Using XPath to check for products title
        return self.is_element_visible(SauceDemoLocators.PRODUCTS_TITLE)
    
    def logout(self):
        """Logout from application"""
        # Using CSS Selector for burger menu
        self.click_element(SauceDemoLocators.BURGER_MENU)
        
        # Using ID for logout link
        self.click_element(SauceDemoLocators.LOGOUT_LINK)
    
    def is_logout_successful(self):
        """Check if logout was successful"""
        # Check if login button is visible again
        return self.is_element_visible(SauceDemoLocators.LOGIN_BUTTON)