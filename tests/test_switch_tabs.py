from time import sleep

import pytest
from utils.constants import Locators, MovieTitles


class TestSwitchTab:

    @pytest.mark.parametrize("tab, expected_title", [
        (Locators.TREND_TAB, MovieTitles.THE_SMASHING_MAN),
        (Locators.NEWEST_TAB, MovieTitles.AFTERBURN),
        (Locators.TOP_RATED_TAB, MovieTitles.THE_SHAWSHANK),
    ])
    def test_switch_between_tabs(self, home_page, tab, expected_title):
        """
        Test switching between Trend, Newest, and Top Rated tabs
        and verifying expected movie titles are visible.
        """
        home_page.click_tab(tab)
        sleep(5)
        visible_titles = home_page.get_available_movie_titles()

        assert expected_title in visible_titles, \
            f"'{expected_title}' not found after switching to {tab} tab"
