import data
import helpers


class TestUrbanRoutes:
    '''Urban Routes Test Suite'''
    import helpers

    @classmethod
    def setup_class( cls ):
        '''Test Initializer for this Suite'''
        if helpers.is_url_reachable( data.URBAN_ROUTES_URL ):
            print( 'Connected to the Urban Routes server' )
        else:
            print( 'Cannot connect to Urban Routes.  Check the server is on and running' )

    def test_set_route( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_select_plan( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_fill_phone_number( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_fill_card( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_comment_for_driver( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_order_blanket_and_handkerchiefs( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_order_2_ice_creams( self ):
        '''undefined'''
        # TODO: Add in S8
        pass

    def test_car_search_model_appears( self ):
        '''undefined'''
        # TODO: Add in S8
        pass
