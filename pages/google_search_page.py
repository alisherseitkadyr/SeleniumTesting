from pages.base_page import BasePage
from locators.google_locators import GoogleLocators
from config import Config
from selenium.webdriver.common.by import By

class GoogleSearchPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    def load_google(self):
        """Navigate to Google"""
        self.driver.get(Config.GOOGLE_URL)
    
    def search_for_term(self, search_term):
        """Perform search using different locator types"""
        # Using CSS Selector
        self.send_keys((By.CSS_SELECTOR, GoogleLocators.SEARCH_BOX_CSS), search_term)
        
        # Using XPath for search button
        self.click_element((By.XPATH, GoogleLocators.SEARCH_BUTTON_XPATH))
    
    def get_search_results_count(self):
        """Get count of search results"""
        results = self.find_elements((By.CSS_SELECTOR, GoogleLocators.SEARCH_RESULTS_CSS))
        return len(results)
    
    def get_first_result_text(self):
        """Get text of first search result"""
        # Using XPath for first result
        return self.get_text((By.XPATH, GoogleLocators.FIRST_RESULT_LINK_XPATH))
    
    def is_search_results_displayed(self):
        """Check if search results are displayed"""
        return self.is_element_visible((By.XPATH, GoogleLocators.RESULT_STATS_XPATH))