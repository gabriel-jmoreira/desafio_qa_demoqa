import os
import sys
import pytest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def setup_chromedriver():
    """Resolve o caminho do ChromeDriver (preferindo webdriver-manager)."""
    local_dir = r"C:\chromedriver"
    local_exe = os.path.join(local_dir, "chromedriver.exe")
    if os.path.exists(local_exe):
        return local_exe

    try:
        candidate = ChromeDriverManager().install()

        candidate_path = Path(candidate)
        if candidate_path.is_file() and candidate_path.suffix.lower() == ".exe":
            return str(candidate_path)

        search_root = candidate_path.parent if candidate_path.is_file() else candidate_path
        for exe in search_root.rglob("chromedriver*.exe"):
            return str(exe)

        return str(candidate_path)
    except Exception:
        return None

@pytest.fixture(scope="function")
def driver():
    """Fixture para configurar e encerrar o WebDriver do Chrome."""
    driver = None
    try:
        print("\nIniciando o navegador Chrome...")

        chrome_options = ChromeOptions()

        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)

        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        print("Configurando o ChromeDriver...")

        chromedriver_path = setup_chromedriver()

        service = ChromeService(executable_path=chromedriver_path) if chromedriver_path else ChromeService()
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        print("Navegador iniciado com sucesso!")

        driver.implicitly_wait(10)

        yield driver
        
    except Exception as e:
        error_msg = f"Erro ao configurar o WebDriver: {str(e)}"
        print(f"\n{'-'*50}")
        print("ERRO:", error_msg)
        print(f"{'='*50}")
        raise
        
    finally:
        if 'driver' in locals() and driver is not None:
            try:
                print("\nFechando o navegador...")
                driver.quit()
                print("Navegador fechado com sucesso!")
            except Exception as e:
                print(f"Erro ao fechar o WebDriver: {str(e)}")

@pytest.fixture(scope="function")
def home_page(driver):
    """Fixture que retorna a página inicial já inicializada."""
    from pages.home_page import HomePage
    return HomePage(driver)

@pytest.fixture(scope="function")
def forms_page(driver):
    """Fixture que retorna a página de formulários já inicializada."""
    from pages.forms_page import FormsPage
    return FormsPage(driver)

@pytest.fixture(scope="function")
def sortable_page(driver):
    from pages.sortable_page import SortablePage
    return SortablePage(driver)

@pytest.fixture(scope="function")
def browser_windows_page(driver):
    from pages.browser_windows_page import BrowserWindowsPage
    return BrowserWindowsPage(driver)

@pytest.fixture(scope="function")
def web_tables_page(driver):
    from pages.web_tables_page import WebTablesPage
    return WebTablesPage(driver)

@pytest.fixture(scope="function")
def progress_bar_page(driver):
    from pages.progress_bar_page import ProgressBarPage
    return ProgressBarPage(driver)
