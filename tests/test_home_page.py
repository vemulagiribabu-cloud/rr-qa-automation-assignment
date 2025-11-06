from time import sleep

import pytest
from pages.dashboard_page import HomePage


class TestHomePage:
    def test_home_page_loads(self):
        page = HomePage(self.driver)
        sleep(5)
        #Check the dashboard page rendered successfully
        assert page.is_page_loaded(), "Home page did not load correctly."