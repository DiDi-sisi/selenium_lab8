import pytest
from selenium.webdriver.common.by import By
from pages.tables_page import TablesPage
from pages.dynamic_content_page import DynamicContentPage

BASE_URL = "https://the-internet.herokuapp.com"

def test_table_row_count(browser):
    page = TablesPage(browser)
    page.open(f"{BASE_URL}/tables")
    assert page.get_table_row_count() == 8

def test_table_column_sum(browser):
    page = TablesPage(browser)
    page.open(f"{BASE_URL}/tables")
    
    sums = page.get_column_data(column_index=3)
    numeric_sums = []
    for s in sums:
        clean_str = s.replace("$", "").replace(",", "")
        numeric_sums.append(float(clean_str))
        
    assert len(numeric_sums) == 8
    assert all(num > 0 for num in numeric_sums)

def test_table_sort_by_header(browser):
    page = TablesPage(browser)
    page.open(f"{BASE_URL}/tables")
    

    original_sums = page.get_column_data(column_index=3)
    

    due_header = browser.find_elements(By.CSS_SELECTOR, "table thead th")[3]
    due_header.click()
    

    sorted_sums = page.get_column_data(column_index=3)
    

    assert original_sums != sorted_sums, "Сортировка не изменила порядок элементов"
def test_dynamic_content_structure(browser):
    page = DynamicContentPage(browser)
    page.open(f"{BASE_URL}/dynamic_content")
    assert page.get_blocks_count() == 4

def test_dynamic_content_reload(browser):
    page = DynamicContentPage(browser)
    page.open(f"{BASE_URL}/dynamic_content")
    
    old_texts = page.get_block_texts()
    page.reload_page()
    new_texts = page.get_block_texts()
    
    assert old_texts != new_texts

def test_stale_element_exception(browser):
    page = DynamicContentPage(browser)
    page.open(f"{BASE_URL}/dynamic_content")
    
    first_block = page.find_element((By.CSS_SELECTOR, "#content .row"))
    original_text = first_block.text
    
    page.reload_page()
    
    try:
        _ = first_block.text
        assert False, "Ожидалось исключение StaleElementReferenceException, но его не произошло"
    except Exception as e:
        assert "stale element reference" in str(e).lower()