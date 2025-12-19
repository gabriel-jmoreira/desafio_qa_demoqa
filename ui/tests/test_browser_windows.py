import os
import sys
import pytest
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestBrowserWindows:
    def test_new_window_validacao_mensagem(self, home_page, browser_windows_page):
        (home_page
            .open()
            .navigate_to_alerts_frame_windows()
            .open_browser_windows())

        original_window = browser_windows_page.driver.current_window_handle
        existing_windows = set(browser_windows_page.driver.window_handles)

        browser_windows_page.open_new_window()

        browser_windows_page.wait.until(lambda d: len(d.window_handles) > len(existing_windows))
        new_handles = [h for h in browser_windows_page.driver.window_handles if h not in existing_windows]
        assert len(new_handles) == 1

        browser_windows_page.driver.switch_to.window(new_handles[0])
        assert "This is a sample page" in browser_windows_page.driver.page_source

        browser_windows_page.driver.close()
        browser_windows_page.driver.switch_to.window(original_window)

        assert browser_windows_page.driver.current_window_handle == original_window
