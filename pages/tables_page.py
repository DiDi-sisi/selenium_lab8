from selenium.webdriver.common.by import By
from .base_page import BasePage

class TablesPage(BasePage):
    HEADERS = (By.CSS_SELECTOR, "table thead th")
    ROWS = (By.CSS_SELECTOR, "table tbody tr")

    def click_header(self, header_text):
        # Ищем заголовок, внутри которого есть span с нужным текстом
        locator = (By.XPATH, f"//th[.//span[contains(text(), '{header_text}')]]")
        self.click(locator)
        return self

    def get_column_data(self, column_index):
        data = []
        rows = self.driver.find_elements(*self.ROWS)
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            data.append(cells[column_index].text)
        return data

    def get_headers(self):
        headers = self.driver.find_elements(*self.HEADERS)
        return [header.text for header in headers]

    def get_table_row_count(self):
        return len(self.driver.find_elements(*self.ROWS))