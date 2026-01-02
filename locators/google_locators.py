from selenium.webdriver.common.by import By

class GoogleLocators:
    # CSS Selectors
    # Use input[name='q'] which is more reliable for Google search box
    SEARCH_BOX_CSS = "input[name='q']"
    SEARCH_BUTTON_CSS = "input[value='Google Search']"
    SEARCH_RESULTS_CSS = "div#search div.g"
    
    # XPath
    SEARCH_BOX_XPATH = "//textarea[@name='q']"
    FIRST_RESULT_LINK_XPATH = "//div[@id='search']//a"
    RESULT_STATS_XPATH = "//div[@id='result-stats']"
    
    # Class-based
    SEARCH_RESULTS_CLASS = "g"