import os
import sys
from selenium.webdriver.common.by import By
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_page import BasePage


class WebTablesPage(BasePage):
    """Página Web Tables (Elements) do DemoQA."""

    ADD_BUTTON = (By.ID, "addNewRecordButton")
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    AGE = (By.ID, "age")
    SALARY = (By.ID, "salary")
    DEPARTMENT = (By.ID, "department")
    SUBMIT = (By.ID, "submit")

    def add_record(self, first_name, last_name, email, age, salary, department):
        self.click(self.ADD_BUTTON)
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.EMAIL, email)
        self.type(self.AGE, str(age))
        self.type(self.SALARY, str(salary))
        self.type(self.DEPARTMENT, department)
        self.click(self.SUBMIT)
        return self

    def _row_by_email_locator(self, email: str):
        return (By.XPATH, f"//div[@role='row' and .//div[text()='{email}']]")

    def is_row_present(self, email: str) -> bool:
        return self.is_displayed(self._row_by_email_locator(email))

    def edit_record_by_email(self, email: str, new_first_name: str):
        row = self._row_by_email_locator(email)
        edit_btn = (By.XPATH, f"{row[1]}//span[@title='Edit']")
        self.click(edit_btn)
        self.type(self.FIRST_NAME, new_first_name)
        self.click(self.SUBMIT)
        return self

    def delete_record_by_email(self, email: str):
        row = self._row_by_email_locator(email)
        delete_btn = (By.XPATH, f"{row[1]}//span[@title='Delete']")
        self.click(delete_btn)
        return self
