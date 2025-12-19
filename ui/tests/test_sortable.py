import os
import sys
import pytest
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestSortable:
    def test_sortable_order_crescente(self, home_page, sortable_page):
        (home_page
            .open()
            .navigate_to_interactions()
            .open_sortable())

        desired_order = ["One", "Two", "Three", "Four", "Five", "Six"]
        sortable_page.reorder_list_to(desired_order)

        assert sortable_page.get_list_texts() == desired_order
