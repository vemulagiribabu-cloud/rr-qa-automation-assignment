from time import sleep
from pages.pagination import PaginationPage

class TestPagination:

    def test_scroll_to_pagination_buttons(self, home_page):
        pagination_page = PaginationPage(home_page.driver)

        # Check the next and previous button after the scroll
        next_btn, prev_btn = pagination_page.scroll_to_pagination_buttons()
        sleep(5)

        # Verify the button in footer section
        assert next_btn.is_displayed(), "'Next' button not visible after scrolling."
        assert prev_btn.is_displayed(), "'Previous' button not visible after scrolling."

        #  Get current page number
        current_page = pagination_page.get_active_page_number()

        #  Click Next
        pagination_page.click_next_page()
        next_page = pagination_page.get_active_page_number()

        #check is that moved to next page
        assert next_page != current_page, f"Page did not change after clicking Next (still on {current_page})"

        # Click Previous button
        pagination_page.click_previous_page()
        previous_page = pagination_page.get_active_page_number()

        # check is that moved to previous page
        assert previous_page == current_page, f"Did not return to original page ({current_page}) after clicking Previous"