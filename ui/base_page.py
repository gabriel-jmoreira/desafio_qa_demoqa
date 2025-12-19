from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

class BasePage:
    """
    Classe base para todas as páginas do projeto.
    Contém métodos comuns que podem ser utilizados por todas as páginas.
    """
    
    def __init__(self, driver):
        """Inicializa a página com o driver do Selenium."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_element(self, locator):
        """Aguarda até que um elemento esteja visível na página."""
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def click(self, locator):
        """Clica em um elemento após aguardar que ele esteja clicável."""
        self.close_fixed_banner_if_present()
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.close_fixed_banner_if_present()
            try:
                self.scroll_to_element(locator)
            except Exception:
                pass
            self.js_click(locator)
    
    def type_text(self, locator, text):
        """Digita um texto em um campo de entrada."""
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def type(self, locator, text):
        """Alias para type_text (compatibilidade com Pages existentes)."""
        self.type_text(locator, text)

    def js_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def close_fixed_banner_if_present(self):
        try:
            banner = self.driver.find_element(By.ID, "fixedban")
            if banner.is_displayed():
                try:
                    close_btn = self.driver.find_element(By.ID, "close-fixedban")
                    self.driver.execute_script("arguments[0].click();", close_btn)
                except Exception:
                    self.driver.execute_script("arguments[0].style.display='none';", banner)
        except Exception:
            return

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait.until(EC.presence_of_element_located(source_locator))
        target = self.wait.until(EC.presence_of_element_located(target_locator))
        ActionChains(self.driver).drag_and_drop(source, target).perform()
    
    def get_text(self, locator):
        """Obtém o texto de um elemento."""
        return self.wait_for_element(locator).text
    
    def is_displayed(self, locator):
        """Verifica se um elemento está visível na página."""
        try:
            return self.wait_for_element(locator).is_displayed()
        except:
            return False
            
    def scroll_to_element(self, *locator):
        """Rola a página até o elemento especificado."""
        if len(locator) == 1 and isinstance(locator[0], tuple):
            normalized = locator[0]
        else:
            normalized = locator

        element = self.wait_for_element(normalized)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        return element
