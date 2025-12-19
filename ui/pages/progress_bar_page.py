import os
import sys
import time
from selenium.webdriver.common.by import By
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_page import BasePage


class ProgressBarPage(BasePage):
    """Página Progress Bar (Widgets) do DemoQA."""

    START_STOP_BUTTON = (By.ID, "startStopButton")
    RESET_BUTTON = (By.ID, "resetButton")
    PROGRESS_BAR = (By.CSS_SELECTOR, "div[role='progressbar']")

    def start(self):
        self.click(self.START_STOP_BUTTON)
        return self

    def stop(self):
        self.click(self.START_STOP_BUTTON)
        return self

    def reset(self):
        self.click(self.RESET_BUTTON)
        return self

    def get_value(self) -> int:
        els = self.driver.find_elements(*self.PROGRESS_BAR)
        if not els:
            return 0

        val = els[0].get_attribute("aria-valuenow")
        try:
            return int(val)
        except Exception:
            return 0

    def wait_until_value_equals(self, expected_value: int, timeout_seconds: float = 10.0):
        end = time.time() + timeout_seconds
        while time.time() < end:
            if self.get_value() == expected_value:
                return self
            time.sleep(0.1)
        return self

    def wait_until_value_at_least(self, min_value: int, timeout_seconds: float = 10.0):
        end = time.time() + timeout_seconds
        while time.time() < end:
            if self.get_value() >= min_value:
                return self
            time.sleep(0.1)
        return self

    def wait_until_complete(self, timeout_seconds: float = 20.0):
        end = time.time() + timeout_seconds
        while time.time() < end:
            if self.get_value() >= 100:
                return self
            time.sleep(0.1)
        return self
