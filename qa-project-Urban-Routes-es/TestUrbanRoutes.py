
from selenium import webdriver
import data as data
from UrbanRoutesPage import UrbanRoutesPage
import helpers as helpers

class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        from selenium.webdriver.chrome.options import Options
        chrome_options: Options = Options()
        chrome_options.set_capability( "goog:loggingPrefs", {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()
        cls.routes_page = UrbanRoutesPage(cls.driver)

    #1. INGRESAR RUTA
    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        self.routes_page.wait_until_loaded()
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

        # 2. seleccionar taxi
    def test_taxi_button (self):
        assert self.routes_page.is_enable_taxi_button() ==  True, \
                "El botón Pedir un taxi  está habilitado"
        self.routes_page.taxi_button()
        self.routes_page.select_tarif_comfort()

    #3. seleccionar el telefono
    def test_set_phone_number(self):
        number = data.phone_number
        self.routes_page.set_number(number)
        sms = helpers.retrieve_phone_code(self.driver)
        self.routes_page.set_code(sms)
        assert self.routes_page.get_number() == number

    #4. agregar targeta como metodo de pago
    def test_add_card(self):
        number =data.card_number
        code = data.card_code
        self.routes_page.set_card(number, code)
        assert self.routes_page.get_card_number() == number
        assert self.routes_page.get_code() == code
        self.routes_page.close_window_payment_methhod()

    def test_message_for_driver(self):
        message = data.message_for_driver
        self.routes_page.set_message_for_driver(message)
        assert self.routes_page.get_message_for_driver() == message, \
                "El mensaje para el conductor coincide"

    def test_request_blanket_and_tissues(self):
        self.routes_page.set_blanket_and_tissues_selected()
        assert self.routes_page.is_selected_blanket_and_tissues_selected() == True, \
                "La manta o los pañuelos quedaron seleccionados"

    def test_add_icecream(self):
        ice_cream = data.ice_cream
        self.routes_page.set_icecream_count(ice_cream)
        assert self.routes_page.get_icecream_count() == '2', \
                "La cantidad de helados no es correcta"

    def test_call_taxi(self):
        assert self.routes_page.is_enable_call_taxi_buttopn() == True
        self.routes_page.click_call_taxi()

        @classmethod
        def teardown_class(cls):
            cls.driver.quit()

