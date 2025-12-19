import os
import sys
import random
import string
import pytest
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestWebTables:
    def test_crud_web_tables(self, home_page, web_tables_page):
        def rand_str(n: int) -> str:
            return "".join(random.choices(string.ascii_letters, k=n))

        first_name = rand_str(6)
        last_name = rand_str(8)
        email = f"{rand_str(6).lower()}@example.com"
        age = random.randint(18, 70)
        salary = random.randint(1000, 9000)
        department = "QA"

        (home_page
            .open()
            .navigate_to_elements()
            .open_web_tables())

        web_tables_page.add_record(first_name, last_name, email, age, salary, department)
        assert web_tables_page.is_row_present(email)

        new_first_name = rand_str(7)
        web_tables_page.edit_record_by_email(email, new_first_name)
        assert web_tables_page.is_row_present(email)

        web_tables_page.delete_record_by_email(email)
        assert not web_tables_page.is_row_present(email)
