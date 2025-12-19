import os
import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_page import BasePage


class SortablePage(BasePage):
    """Página Sortable (Interactions) do DemoQA."""

    LIST_ITEMS = (By.CSS_SELECTOR, "#demo-tabpane-list .list-group-item")

    def get_list_texts(self):
        return [el.text.strip() for el in self.driver.find_elements(*self.LIST_ITEMS)]

    def reorder_list_to(self, desired_order):
        """Reordena a lista para a ordem desejada via drag and drop."""
        for i, desired in enumerate(desired_order):
            items = self.driver.find_elements(*self.LIST_ITEMS)
            texts = [el.text.strip() for el in items]
            if i >= len(items):
                break

            if texts[i] == desired:
                continue

            try:
                source_index = texts.index(desired)
            except ValueError:
                continue

            source = items[source_index]
            target = items[i]
            ActionChains(self.driver).click_and_hold(source).move_to_element(target).release().perform()

        return self
