import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.google_search_page import GoogleSearchPage
from config import Config

@pytest.fixture
def driver():
    """Setup WebDriver"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    
    yield driver
    
    driver.quit()

@allure.feature("Search Functionality")
@allure.story("Google Search Test")
class TestGoogleSearch:
    
    @allure.title("Test Google Search Functionality")
    @allure.description("Test search functionality on Google with CSS and XPath locators")
    def test_google_search(self, driver):
        """Test search functionality"""
        
        # Initialize page object
        google_page = GoogleSearchPage(driver)
        
        # Step 1: Load Google
        with allure.step("Navigate to Google"):
            google_page.load_google()
            google_page.take_screenshot("google_homepage")
        
        # Step 2: Perform search
        with allure.step(f"Search for term: {Config.SEARCH_TERM}"):
            google_page.search_for_term(Config.SEARCH_TERM)
            google_page.take_screenshot("after_search")
        
        # Step 3: Verify results
        with allure.step("Verify search results are displayed"):
            assert google_page.is_search_results_displayed(), "Search results not displayed"
        
        # Step 4: Check results count
        with allure.step("Check search results count"):
            results_count = google_page.get_search_results_count()
            assert results_count > 0, f"Expected results > 0, got {results_count}"
            
            # Log result count
            allure.attach(f"Search results count: {results_count}", 
                         name="Results Count", 
                         attachment_type=allure.attachment_type.TEXT)
        
        # Step 5: Get first result
        with allure.step("Get first search result"):
            try:
                first_result = google_page.get_first_result_text()
                allure.attach(f"First result: {first_result[:100]}...", 
                            name="First Result", 
                            attachment_type=allure.attachment_type.TEXT)
            except Exception as e:
                print(f"Could not get first result: {e}")
        
        print("✓ Search functionality test completed successfully")