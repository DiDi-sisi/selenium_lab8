from selenium.webdriver.common.by import By
from .base_page import BasePage

class DynamicContentPage(BasePage):
    CONTENT_BLOCKS = (By.CSS_SELECTOR, "#content .row")
    RELOAD_BUTTON = (By.LINK_TEXT, "click here")

    def get_blocks_count(self):
        return len(self.driver.find_elements(*self.CONTENT_BLOCKS))

    def get_block_texts(self):
        blocks = self.driver.find_elements(*self.CONTENT_BLOCKS)
        return [block.text for block in blocks]

    def reload_page(self):
        self.click(self.RELOAD_BUTTON)
        return self