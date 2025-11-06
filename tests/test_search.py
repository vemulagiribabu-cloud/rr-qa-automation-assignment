from time import sleep

import pytest
from utils.constants import MovieTitles

class TestSearch:
    def test_search_valid_title(self, home_page):
        home_page.search(MovieTitles.AFTERBURN)
        sleep(5)
        assert MovieTitles.AFTERBURN in home_page.get_available_movie_titles(), \
            f"'{MovieTitles.AFTERBURN}' not found in Trend tab"

    def test_search_invalid_title(self, home_page):
        home_page.search(MovieTitles.INVALID_TITLE)
        sleep(5)
        assert home_page.is_no_results_displayed(), "No 'No results found.' message was shown."
