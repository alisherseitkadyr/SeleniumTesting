from pages.base_page import BasePage
from locators.phptravels_locators import PHPTravelsLocators
from config import Config
from selenium.webdriver.support.select import Select
import time
from selenium.webdriver.common.by import By

class PHPTravelsFlightPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    def load_page(self):
        """Navigate to PHPTravels"""
        self.driver.get(Config.PHP_TRAVELS_URL)
        time.sleep(3)  # Wait for page to load
    
    def navigate_to_flights(self):
        """Navigate to flights section"""
        # Using XPath for flights tab
        self.click_element(PHPTravelsLocators.FLIGHTS_TAB)
        time.sleep(2)
    
    def search_flights(self, from_city, to_city):
        """Search for flights"""
        # Select one-way flight using XPath
        self.click_element(PHPTravelsLocators.FLIGHT_TYPE_ONE_WAY)
        
        # Enter departure city using XPath
        from_input = self.find_element(PHPTravelsLocators.FROM_CITY_INPUT)
        from_input.clear()
        from_input.send_keys(from_city)
        time.sleep(2)
        
        # Select from dropdown (dynamic XPath)
        from_dropdown_locator = (
            By.XPATH, 
            PHPTravelsLocators.FROM_CITY_DROPDOWN[1].format(from_city)
        )
        self.click_element(from_dropdown_locator)
        
        # Enter destination city using XPath
        to_input = self.find_element(PHPTravelsLocators.TO_CITY_INPUT)
        to_input.clear()
        to_input.send_keys(to_city)
        time.sleep(2)
        
        # Select to dropdown (dynamic XPath)
        to_dropdown_locator = (
            By.XPATH, 
            PHPTravelsLocators.TO_CITY_DROPDOWN[1].format(to_city)
        )
        self.click_element(to_dropdown_locator)
        
        # Click search button
        self.click_element(PHPTravelsLocators.SEARCH_BUTTON)
        time.sleep(3)
    
    def are_flight_results_displayed(self):
        """Check if flight results are displayed"""
        return self.is_element_visible(PHPTravelsLocators.SEARCH_RESULTS_TITLE)
    
    def select_first_flight(self):
        """Select first available flight"""
        # Using CSS Selector to find available flights
        flights = self.find_elements(PHPTravelsLocators.AVAILABLE_FLIGHTS)
        if flights:
            # Click Book Now for first flight using XPath
            self.click_element(PHPTravelsLocators.BOOK_NOW_BUTTON)
            time.sleep(3)
            return True
        return False
    
    def fill_passenger_details(self):
        """Fill passenger details with title checkpoint"""
        # Title checkpoint - using dropdown with CSS selector in a different way
        title_dropdown = self.find_element(PHPTravelsLocators.PASSENGER_TITLE)
        select = Select(title_dropdown)
        
        # Select title (Mr./Mrs./Miss)
        select.select_by_value("Mr")
        
        # Fill other details using various locators
        self.send_keys(PHPTravelsLocators.PASSENGER_FIRST_NAME, "John")
        self.send_keys(PHPTravelsLocators.PASSENGER_LAST_NAME, "Doe")
        self.send_keys(PHPTravelsLocators.PASSENGER_EMAIL, "john.doe@test.com")
        self.send_keys(PHPTravelsLocators.PASSENGER_PHONE, "1234567890")
        
        # Scroll to confirm button
        self.scroll_to_element(PHPTravelsLocators.CONFIRM_BOOKING_BUTTON)
    
    def confirm_booking(self):
        """Confirm the booking"""
        self.click_element(PHPTravelsLocators.CONFIRM_BOOKING_BUTTON)
        time.sleep(5)
    
    def is_booking_confirmed(self):
        """Check if booking is confirmed"""
        return self.is_element_visible(PHPTravelsLocators.BOOKING_CONFIRMATION_TITLE)