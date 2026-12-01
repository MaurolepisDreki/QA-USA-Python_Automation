from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import data
import helpers


class UrbanRoutesPage:
    FROM_LOCATOR = (By.ID, 'from')
    TO_LOCATOR = (By.ID, 'to')
    CALL_TAXI_LOCATOR = (By.XPATH, '//button[contains(text(),"Call a taxi")]')
    PLAN_OPTION_TEMPLATE = '//div[contains(@class, "tcard")][.//div[text()="{}"]]'
    ACTIVE_PLAN_LOCATOR = (By.CSS_SELECTOR, '.tcard.active .tcard-title')
    PHONE_BUTTON_LOCATOR = (By.CLASS_NAME, 'np-button')
    PHONE_INPUT_LOCATOR = (By.ID, 'phone')
    NEXT_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Next"]')
    PHONE_CODE_INPUT_LOCATOR = (By.CSS_SELECTOR, '.number-picker #code')
    CONFIRM_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Confirm"]')
    PHONE_VALUE_LOCATOR = (By.CLASS_NAME, 'np-text')
    PAYMENT_METHOD_LOCATOR = (By.CLASS_NAME, 'pp-button')
    ADD_CARD_LOCATOR = (By.XPATH, '//div[@class="pp-title" and text()="Add card"]')
    CARD_NUMBER_LOCATOR = (By.XPATH, '//div[@class="card-wrapper"]//input[@id="number"]')
    CARD_CODE_LOCATOR = (By.XPATH, '//div[@class="card-wrapper"]//input[@id="code"]')
    LINK_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Link"]')
    PAYMENT_VALUE_LOCATOR = (By.CLASS_NAME, 'pp-value-text')
    COMMENT_LOCATOR = (By.ID, 'comment')
    BLANKET_SWITCH_LOCATOR = (By.XPATH, '//div[text()="Blanket and handkerchiefs"]/..//span[@class="slider round"]')
    BLANKET_STATE_LOCATOR = (By.XPATH, '//div[text()="Blanket and handkerchiefs"]/..//input[@class="switch-input"]')
    ICE_CREAM_PLUS_LOCATOR = (By.XPATH, '//div[text()="Ice cream"]/..//div[@class="counter-plus"]')
    ICE_CREAM_COUNT_LOCATOR = (By.XPATH, '//div[text()="Ice cream"]/..//div[@class="counter-value"]')
    ORDER_BUTTON_LOCATOR = (By.CLASS_NAME, 'smart-button')
    CAR_SEARCH_MODAL_LOCATOR = (By.CLASS_NAME, 'order-header-title')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_from_location(self, from_text):
        """Enter Text into From field"""
        self.driver.find_element(*self.FROM_LOCATOR).send_keys(from_text)

    def get_from_location(self):
        """Retrieve Text from From field"""
        return self.driver.find_element(*self.FROM_LOCATOR).get_property('value')

    def enter_to_location(self, to_text):
        """Enter Text into To field"""
        self.driver.find_element(*self.TO_LOCATOR).send_keys(to_text)

    def get_to_location(self):
        """Retrieve Text from To field"""
        return self.driver.find_element(*self.TO_LOCATOR).get_property('value')

    def enter_locations(self, from_, to):
        """Test setup helper routine"""
        self.enter_from_location(from_)
        self.enter_to_location(to)

    def click_call_taxi(self):
        """Click on Call a Taxi button"""
        self.wait.until(EC.element_to_be_clickable(self.CALL_TAXI_LOCATOR)).click()

    def click_supportive_option(self):
        """Click the Supportive option"""
        self.select_plan(data.PLAN)

    def get_active_plan(self):
        """Return the name of the selected plan"""
        return self.wait.until(EC.visibility_of_element_located(self.ACTIVE_PLAN_LOCATOR)).text

    def plan_option_locator(self, plan_name):
        """Build the locator for a tariff card by its title"""
        return By.XPATH, self.PLAN_OPTION_TEMPLATE.format(plan_name)

    def select_plan(self, plan_name):
        """Select a tariff unless it is already active"""
        if self.get_active_plan() != plan_name:
            self.wait.until(EC.element_to_be_clickable(self.plan_option_locator(plan_name))).click()

    def enter_phone_number(self, phone_number):
        """Enter a phone number in the phone number field"""
        self.wait.until(EC.element_to_be_clickable(self.PHONE_BUTTON_LOCATOR)).click()
        self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT_LOCATOR)).send_keys(phone_number)
        self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON_LOCATOR)).click()
        self.wait.until(EC.visibility_of_element_located(self.PHONE_CODE_INPUT_LOCATOR)).send_keys(helpers.retrieve_phone_code(self.driver))
        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_BUTTON_LOCATOR)).click()

    def get_phone_number(self):
        """Return the phone number currently in the phone number field"""
        return self.wait.until(EC.visibility_of_element_located(self.PHONE_VALUE_LOCATOR)).text

    def enter_card(self, card_number, card_code):
        """Add a payment card through the payment method prompt"""
        self.wait.until(EC.element_to_be_clickable(self.PAYMENT_METHOD_LOCATOR)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_LOCATOR)).click()
        self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER_LOCATOR)).send_keys(card_number)
        self.wait.until(EC.visibility_of_element_located(self.CARD_CODE_LOCATOR)).send_keys(card_code + "\t")
        self.wait.until(EC.element_to_be_clickable(self.LINK_BUTTON_LOCATOR)).click()

    def get_payment_method(self):
        """Return the currently selected payment method"""
        return self.wait.until(EC.visibility_of_element_located(self.PAYMENT_VALUE_LOCATOR)).text

    def enter_driver_comment(self, msg):
        """Locate and enter a comment for the driver"""
        self.wait.until(EC.visibility_of_element_located(self.COMMENT_LOCATOR)).send_keys(msg)

    def get_driver_comment(self):
        """Return the comment left for the driver"""
        return self.wait.until(EC.visibility_of_element_located(self.COMMENT_LOCATOR)).get_property('value')

    def toggle_blanket_option(self):
        """Toggle the blanket option on/off"""
        self.wait.until(EC.element_to_be_clickable(self.BLANKET_SWITCH_LOCATOR)).click()

    def order_blanket(self, value=True):
        """Set the state of the blanket option switch as directed"""
        if self.is_blanket_ordered() != value:
            self.toggle_blanket_option()

    def is_blanket_ordered(self):
        """Get the current state of the blanket option"""
        return self.driver.find_element(*self.BLANKET_STATE_LOCATOR).get_property('checked')

    def increment_ice_cream_count(self):
        """Click the increment button on the ice cream counter"""
        self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS_LOCATOR)).click()

    def order_2_ice_creams(self):
        """Order 2 Ice Creams"""
        for _ in range(2):
            self.increment_ice_cream_count()

    def get_ice_creams_ordered(self):
        """Return the number of ice creams currently selected"""
        return self.driver.find_element(*self.ICE_CREAM_COUNT_LOCATOR).text

    def click_order_button(self):
        """Click the order button"""
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON_LOCATOR)).click()

    def is_order_modal_displayed(self):
        """Return whether the order modal is displayed"""
        return self.driver.find_element(*self.CAR_SEARCH_MODAL_LOCATOR).is_displayed()
