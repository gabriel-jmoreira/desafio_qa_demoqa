import os
import sys
from selenium.webdriver.common.by import By
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_page import BasePage

class HomePage(BasePage):
    """Classe para a página inicial do DemoQA."""

    FORMS_SECTION = (By.XPATH, "//h5[text()='Forms']")
    ELEMENTS_SECTION = (By.XPATH, "//h5[text()='Elements']")
    INTERACTIONS_SECTION = (By.XPATH, "//h5[text()='Interactions']")
    ALERTS_SECTION = (By.XPATH, "//h5[text()='Alerts, Frame & Windows']")
    WIDGETS_SECTION = (By.XPATH, "//h5[text()='Widgets']")

    PRACTICE_FORM = (By.XPATH, "//span[text()='Practice Form']")
    SORTABLE_MENU = (By.XPATH, "//span[text()='Sortable']")
    BROWSER_WINDOWS_MENU = (By.XPATH, "//span[text()='Browser Windows']")
    WEB_TABLES_MENU = (By.XPATH, "//span[text()='Web Tables']")
    PROGRESS_BAR_MENU = (By.XPATH, "//span[text()='Progress Bar']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://demoqa.com/"
    
    def open(self):
        """Abre a página inicial."""
        self.driver.get(self.url)
        return self
    
    def navigate_to_forms(self):
        """Navega até a seção de formulários."""
        self.scroll_to_element(*self.FORMS_SECTION)
        self.click(self.FORMS_SECTION)
        return self

    def navigate_to_elements(self):
        self.scroll_to_element(*self.ELEMENTS_SECTION)
        self.click(self.ELEMENTS_SECTION)
        return self

    def navigate_to_interactions(self):
        self.scroll_to_element(*self.INTERACTIONS_SECTION)
        self.click(self.INTERACTIONS_SECTION)
        return self

    def navigate_to_alerts_frame_windows(self):
        self.scroll_to_element(*self.ALERTS_SECTION)
        self.click(self.ALERTS_SECTION)
        return self

    def navigate_to_widgets(self):
        self.scroll_to_element(*self.WIDGETS_SECTION)
        self.click(self.WIDGETS_SECTION)
        return self
    
    def open_practice_form(self):
        """Abre o formulário de prática."""
        self.click(self.PRACTICE_FORM)
        return self

    def open_sortable(self):
        self.click(self.SORTABLE_MENU)
        return self

    def open_browser_windows(self):
        self.click(self.BROWSER_WINDOWS_MENU)
        return self

    def open_web_tables(self):
        self.click(self.WEB_TABLES_MENU)
        return self

    def open_progress_bar(self):
        self.click(self.PROGRESS_BAR_MENU)
        return self
