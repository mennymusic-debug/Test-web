
from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


#1.crear metodos y localizadores
def set_phone_number_and_reserve(XPATH, param):
    pass



class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    button_taxi = (By.XPATH, '/html/body/div/div/div[3]/div[3]/div[1]/div[3]/div[1]/button')
    element_comfort = (By.XPATH, '//*[@id="root"]/div/div[3]/div[3]/div[2]/div[1]/div[5]/div[1]/img')
    tag_comfort = (By.CSS_SELECTOR, '')
    element_number = (By.CLASS_NAME, 'np-text')
    phone_box = (By.ID, 'phone')
    next_button_number = (By.XPATH, '//*[@id="root"]/div/div[1]/div[2]/div[1]/form/div[2]/button')
    code_box = (By.ID, 'code')
    button_confirm_code = (By.XPATH, '//*[@id="root"]/div/div[1]/div[2]/div[2]/form/div[2]/button[1]')
    payment_method_button = (By.CLASS_NAME, 'pp-text')
    add_card_button = (By.CLASS_NAME, 'pp-plus')
    card_number = (By.ID, 'number')
    code_card = (By.NAME, 'code')
    confirm_card = (By.XPATH, "//button[text()='Add']")
    close_button_code_phone = (By.XPATH, '/html/body/div/div/div[1]/div[2]/div[2]/button')
    box_phone_number_addded = (By.CSS_SELECTOR, 'div.np-text')
    #close_button_payment_section=(By.CSS_SELECTOR, 'button.close-button-selection-close')
    close_button_payment = (By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div[1]/button')
    message_for_driver = (By.ID, 'comment')
    blanket_and_tissues_selected = (By.CSS_SELECTOR, 'div.switch')
    check_blanket_and_tissues_selected = (By.CSS_SELECTOR, 'div.switch > input')
    add_icecream_count = (By.CSS_SELECTOR, 'div.counter-plus')
    label_icecream_count = (By.CSS_SELECTOR, 'div.counter-value')
    call_taxi = (By.CLASS_NAME, 'smart-button-main')

    #2. crear contructor
    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route (self, from_adress, to_adress):
        self.driver.find_element(*self.from_field) .send_keys(from_adress)
        self.driver.find_element(*self.to_field).send_keys(to_adress)

    def wait_until_loaded(self):
        wait=WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.from_field))
        wait.until(EC.presence_of_element_located(self.to_field))

    def is_enable_taxi_button(self):
        return self.driver.find_element(*self.button_taxi).is_enabled()


    def taxi_button(self):
        self.driver.find_element(*self.button_taxi).click()

    def select_tarif_comfort(self):
        self.driver.find_element(*self.element_comfort).click()

    def set_number(self, number):
        self.driver.find_element(*self.element_number).click()
        self.driver.find_element(*self.phone_box).send_keys(number)
        self.driver.find_element(*self.next_button_number).click()

    def set_code(self, code):
        #self.driver.find_element(*self.element_code).click()
        self.driver.find_element(*self.code_box).send_keys(code)
        self.driver.find_element(*self.button_confirm_code).click()

    def get_number (self):
        return self.driver.find_element(*self.box_phone_number_addded).text


    def set_card(self,number,code):
        self.driver.find_element(*self.payment_method_button).click()
        self.driver.find_element(*self.add_card_button).click()
        self.driver.find_element(*self.card_number).send_keys(number)
        self.driver.find_element(*self.code_card).send_keys(code)
        self.driver.find_element(*self.card_number).click()

    def get_card_number(self):
        return self.driver.find_element(*self.card_number).get_property('value')

    def get_code(self):
        return self.driver.find_element(*self.code_card).get_property('value')

    def close_window_payment_methhod(self):
        self.driver.find_element(*self.confirm_card).click()
        self.driver.find_element(*self.close_button_payment).click()

    def set_message_for_driver(self, text):
        self.driver.find_element(*self.message_for_driver).send_keys(text)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.message_for_driver).get_attribute('value')

    def set_blanket_and_tissues_selected(self):
        self.driver.find_element(*self.blanket_and_tissues_selected).click()

    def is_selected_blanket_and_tissues_selected(self):
        return self.driver.find_element(*self.check_blanket_and_tissues_selected).is_selected()

    def set_icecream_count(self, ice_quantity):
        for i in range(int(ice_quantity)):
            self.driver.find_element(*self.add_icecream_count).click()

    def get_icecream_count(self):
        return self.driver.find_element(*self.label_icecream_count).text

    def is_enable_call_taxi_buttopn(self):
        return self.driver.find_element(*self.call_taxi).is_enabled()

    def click_call_taxi(self):
        return self.driver.find_element(*self.call_taxi).click()