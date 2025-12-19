import os
import sys
import time
import pytest
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestProgressBar:
    def test_progress_bar_parar_ate_25_e_reset(self, home_page, progress_bar_page):
        (home_page
            .open()
            .navigate_to_widgets()
            .open_progress_bar())

        progress_bar_page.start()
        progress_bar_page.wait_until_value_at_least(5, timeout_seconds=5)

        while True:
            val = progress_bar_page.get_value()
            if val >= 20:
                progress_bar_page.stop()
                break
            time.sleep(0.1)

        stopped_val = progress_bar_page.get_value()
        assert stopped_val <= 25

        progress_bar_page.start()
        progress_bar_page.wait_until_complete(timeout_seconds=30)

        assert progress_bar_page.get_value() >= 100

        progress_bar_page.reset()
        progress_bar_page.wait_until_value_equals(0, timeout_seconds=10)
        assert progress_bar_page.get_value() == 0
