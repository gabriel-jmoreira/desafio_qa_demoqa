import os
import sys
from selenium.webdriver.common.by import By
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_page import BasePage


class BrowserWindowsPage(BasePage):
    """Página Browser Windows (Alerts, Frame & Windows) do DemoQA."""

    NEW_WINDOW_BUTTON = (By.ID, "windowButton")

    def open_new_window(self):
        self.click(self.NEW_WINDOW_BUTTON)
        return self
