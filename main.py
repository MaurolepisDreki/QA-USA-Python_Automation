import data
import helpers
from selenium import webdriver

from pages import UrbanRoutesPage


class TestUrbanRoutes:
    '''Urban Routes Test Suite'''

    @classmethod
    def setup_class(cls):
        '''Test Suite Initializer'''
        # do not modify - we need additional logging enabled in order to retrieve phone confirmation code
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()

        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print('Connected to the Urban Routes server')
        else:
            print('Cannot connect to Urban Routes.  Check the server is on and running')

    def test_set_route(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)

        assert page.get_from_location() == data.ADDRESS_FROM
        assert page.get_to_location() == data.ADDRESS_TO

    def test_select_plan(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)

        assert page.get_active_plan() == data.PLAN

    def test_fill_phone_number(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)
        page.enter_phone_number(data.PHONE_NUMBER)

        assert page.get_phone_number() == data.PHONE_NUMBER

    def test_fill_card(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)
        page.enter_card(data.CARD_NUMBER, data.CARD_CODE)

        assert page.get_payment_method() == 'Card'

    def test_comment_for_driver(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)
        page.enter_driver_comment(data.MESSAGE_FOR_DRIVER)

        assert page.get_driver_comment() == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)
        page.order_blanket()

        assert page.is_blanket_ordered()

    def test_order_2_ice_creams(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)
        page.order_2_ice_creams()

        assert page.get_ice_creams_ordered() == '2'

    def test_car_search_model_appears(self):
        page = UrbanRoutesPage(self.driver)

        self.driver.get(data.URBAN_ROUTES_URL)
        page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_plan(data.PLAN)
        page.enter_phone_number(data.PHONE_NUMBER)
        page.enter_driver_comment(data.MESSAGE_FOR_DRIVER)
        page.click_order_button()

        assert page.is_order_modal_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
