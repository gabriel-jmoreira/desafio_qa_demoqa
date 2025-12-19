import os
import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_page import BasePage

class FormsPage(BasePage):
    """Classe para a página de formulários do DemoQA."""

    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    GENDER_MALE = (By.XPATH, "//label[contains(.,'Male')]")
    GENDER_FEMALE = (By.XPATH, "//label[contains(.,'Female')]")
    GENDER_OTHER = (By.XPATH, "//label[contains(.,'Other')]")
    MOBILE = (By.ID, "userNumber")
    DATE_OF_BIRTH_INPUT = (By.ID, "dateOfBirthInput")
    SUBJECTS_INPUT = (By.ID, "subjectsInput")
    HOBBIES_SPORTS = (By.XPATH, "//label[contains(.,'Sports')]")
    HOBBIES_READING = (By.XPATH, "//label[contains(.,'Reading')]")
    HOBBIES_MUSIC = (By.XPATH, "//label[contains(.,'Music')]")
    SUBMIT_BUTTON = (By.ID, "submit")
    UPLOAD_INPUT = (By.ID, "uploadPicture")
    CURRENT_ADDRESS = (By.ID, "currentAddress")
    STATE_INPUT = (By.ID, "react-select-3-input")
    CITY_INPUT = (By.ID, "react-select-4-input")
    STATE_CONTAINER = (By.ID, "state")
    CITY_CONTAINER = (By.ID, "city")
    SUBMISSION_MODAL = (By.CLASS_NAME, "modal-content")
    CLOSE_MODAL_BUTTON = (By.ID, "closeLargeModal")
    
    def fill_personal_info(self, first_name, last_name, email, gender, mobile):
        """Preenche as informações pessoais no formulário."""
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.EMAIL, email)
        self.select_gender(gender)
        self.type(self.MOBILE, mobile)
        return self
    
    def select_gender(self, gender: str):
        gender_normalized = (gender or "").strip().lower()
        if gender_normalized == "female":
            self.click(self.GENDER_FEMALE)
        elif gender_normalized == "other":
            self.click(self.GENDER_OTHER)
        else:
            self.click(self.GENDER_MALE)
        return self

    def set_date_of_birth(self, date_str: str):
        element = self.wait_for_element(self.DATE_OF_BIRTH_INPUT)
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(date_str)
        element.send_keys(Keys.ENTER)
        return self

    def add_subject(self, subject: str):
        element = self.wait_for_element(self.SUBJECTS_INPUT)
        element.send_keys(subject)
        element.send_keys(Keys.ENTER)
        return self

    def select_hobbies(self, sports: bool = True, reading: bool = True, music: bool = False):
        if sports:
            self.click(self.HOBBIES_SPORTS)
        if reading:
            self.click(self.HOBBIES_READING)
        if music:
            self.click(self.HOBBIES_MUSIC)
        return self

    def upload_file(self, file_path):
        """Faz upload de um arquivo."""
        if os.path.exists(file_path):
            self.driver.find_element(*self.UPLOAD_INPUT).send_keys(file_path)
        return self

    def fill_address(self, address: str):
        self.type(self.CURRENT_ADDRESS, address)
        return self

    def select_state_and_city(self, state: str, city: str):
        self.scroll_to_element(self.STATE_CONTAINER)
        try:
            self.js_click(self.STATE_CONTAINER)
        except Exception:
            pass

        state_el = self.wait_for_element(self.STATE_INPUT)
        self.driver.execute_script("arguments[0].focus();", state_el)
        state_el.send_keys(state)
        state_el.send_keys(Keys.ENTER)

        self.scroll_to_element(self.CITY_CONTAINER)
        try:
            self.js_click(self.CITY_CONTAINER)
        except Exception:
            pass

        city_el = self.wait_for_element(self.CITY_INPUT)
        self.driver.execute_script("arguments[0].focus();", city_el)
        city_el.send_keys(city)
        city_el.send_keys(Keys.ENTER)
        return self

    def submit_form(self):
        """Submete o formulário."""
        self.js_click(self.SUBMIT_BUTTON)
        return self

    def is_submission_successful(self):
        """Verifica se o envio foi bem-sucedido."""
        return self.is_displayed(self.SUBMISSION_MODAL)
    
    def close_modal(self):
        """Fecha o modal de submissão."""
        self.click(self.CLOSE_MODAL_BUTTON)
        return self
