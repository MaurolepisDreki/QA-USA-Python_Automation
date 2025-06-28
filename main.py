import data
import helpers
import logging

LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(logging.INFO)


class TestUrbanRoutes:
    '''Urban Routes Test Suite'''

    @classmethod
    def setup_class(cls):
        ''' Test Suite Initializer'''
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            LOGGER.info('Connected to the Urban Routes server')
        else:
            LOGGER.error('Cannot connect to Urban Routes.  Check the server is on and running')

    def test_set_route(self):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_select_plan(self):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_fill_phone_number(self):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_fill_card(self):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_comment_for_driver(self):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_order_blanket_and_handkerchiefs(self):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_order_2_ice_creams(self):
        '''undefined'''
        #     vvv Adding useless commentary that says what is self-evident in the code
        # vvv Adding loop to iterate twice for order_2_ice_creams
        for _ in range(2):  #< we don't care about the returned value from the range
            # TODO: Add in S8
            pass

    def test_car_search_model_appears(self):
        '''undefined'''
        # TODO: Add in S8
        pass
