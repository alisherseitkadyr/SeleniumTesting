from selenium.webdriver.common.by import By

class PHPTravelsLocators:
    # Home page
    FLIGHTS_TAB = (By.XPATH, "//a[@href='https://phptravels.net/flights' and @class='text-center flights']")
    
    # Flight search form
    FLIGHT_TYPE_ONE_WAY = (By.XPATH, "//label[contains(text(),'One Way')]")
    FROM_CITY_INPUT = (By.XPATH, "//input[@id='autocomplete' and @placeholder='Flying From']")
    FROM_CITY_DROPDOWN = (By.XPATH, "//div[@class='autocomplete-result' and contains(., '{}')]")
    TO_CITY_INPUT = (By.XPATH, "//input[@id='autocomplete2' and @placeholder='To Destination']")
    TO_CITY_DROPDOWN = (By.XPATH, "//div[@class='autocomplete-result' and contains(., '{}')]")
    DEPARTURE_DATE = (By.ID, "departure")
    SEARCH_BUTTON = (By.XPATH, "//button[@id='flights-search' and contains(text(),'Search')]")
    
    # Search results
    SEARCH_RESULTS_TITLE = (By.XPATH, "//h2[contains(text(),'SEARCH RESULTS')]")
    AVAILABLE_FLIGHTS = (By.XPATH, "//div[@class='theme-search-results-item-preview']")
    BOOK_NOW_BUTTON = (By.XPATH, "(//button[contains(text(),'Book Now')])[1]")
    
    # Booking page
    PASSENGER_TITLE = (By.NAME, "title_1")
    PASSENGER_FIRST_NAME = (By.NAME, "firstname_1")
    PASSENGER_LAST_NAME = (By.NAME, "lastname_1")
    PASSENGER_EMAIL = (By.NAME, "email")
    PASSENGER_PHONE = (By.NAME, "phone")
    CONFIRM_BOOKING_BUTTON = (By.XPATH, "//button[contains(text(),'CONFIRM THIS BOOKING')]")
    
    # Confirmation page
    BOOKING_CONFIRMATION_TITLE = (By.XPATH, "//h2[contains(text(),'Booking')]")
    
    # CSS Selectors
    FLIGHTS_TAB_CSS = "a.flights"
    SEARCH_RESULTS_CSS = ".theme-search-results-item-preview"
    PASSENGER_FORM_CSS = "div.booking-page"