from utils.base import BasePage
from utils.constants import PaginationLocators
from time import sleep

class PaginationPage(BasePage):

    def scroll_to_pagination_buttons(self):
        """Scrolls to the pagination section"""
        next_button = self.scroll_to_element(PaginationLocators.NEXT_BUTTON)
        previous_button = self.scroll_to_element(PaginationLocators.PREVIOUS_BUTTON)
        return next_button, previous_button

    def get_active_page_number(self):
        """Return the currently highlighted page number."""
        return self.find(PaginationLocators.ACTIVE_PAGE).text.strip()

    def click_next_page(self):
        """Click the Next button."""
        self.scroll_to_element(PaginationLocators.NEXT_BUTTON)
        self.click(PaginationLocators.NEXT_BUTTON)
        sleep(2)

    def click_previous_page(self):
        """Click the Previous button."""
        self.scroll_to_element(PaginationLocators.PREVIOUS_BUTTON)
        self.click(PaginationLocators.PREVIOUS_BUTTON)
        sleep(2)