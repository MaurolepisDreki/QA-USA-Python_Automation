import data
import helpers


class TestUrbanRoutes:
    '''Urban Routes Test Suite'''

    @classmethod
    def setup_class(cls):
        '''Test Suite Initializer'''
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print('Connected to the Urban Routes server')
        else:
            print('Cannot connect to Urban Routes.  Check the server is on and running')

    def test_set_route(self):
        # TODO: Add in S8
        pass

    def test_select_plan(self):
        # TODO: Add in S8
        pass

    def test_fill_phone_number(self):
        # TODO: Add in S8
        pass

    def test_fill_card(self):
        # TODO: Add in S8
        pass

    def test_comment_for_driver(self):
        # TODO: Add in S8
        pass

    def test_order_blanket_and_handkerchiefs(self):
        # TODO: Add in S8
        pass

    def test_order_2_ice_creams(self):
        #     vvv Adding useless commentary that says what is self-evident in the code
        # vvv Adding loop to iterate twice for order_2_ice_creams
        for _ in range(2):  #< we don't care about the returned value from the range
            # TODO: Add in S8
            pass

    def test_car_search_model_appears(self):
        # TODO: Add in S8
        pass
