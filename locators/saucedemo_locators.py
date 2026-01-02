from selenium.webdriver.common.by import By

class SauceDemoLocators:
    # Login page locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    
    # Home page locators after login
    PRODUCTS_TITLE = (By.CSS_SELECTOR, ".title")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    
    # Logout locators
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    
    # XPath examples
    LOGIN_ERROR_XPATH = "//h3[@data-test='error']"
    PRODUCTS_TITLE_XPATH = "//span[@class='title' and text()='Products']"
    
    # CSS Selector examples
    LOGIN_CONTAINER_CSS = ".login_container"
    BURGER_MENU_CSS = "#react-burger-menu-btn"