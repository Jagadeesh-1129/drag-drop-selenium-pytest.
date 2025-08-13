"""
Drag and Drop Automation using Selenium & Pytest
Website: https://jqueryui.com/droppable/
Positive & Negative test cases with HTML report
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
import time


@pytest.fixture
def setup():
    """Setup Chrome WebDriver"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


def test_drag_drop_positive(setup):
    """
    Positive Test:
    Drag white rectangle into yellow rectangle
    and verify it says 'Dropped!'
    """
    driver = setup
    driver.get("https://jqueryui.com/droppable/")
    driver.switch_to.frame(driver.find_element(By.XPATH, "//iframe"))

    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")

    ActionChains(driver).drag_and_drop(source, target).perform()
    time.sleep(1)  # Just to visually confirm

    assert "Dropped!" in target.text, "Drag and drop failed!"


def test_drag_drop_negative(setup):
    """
    Negative Test:
    Drag white rectangle but do not drop it on yellow rectangle.
    Verify the text is NOT 'Dropped!'
    """
    driver = setup
    driver.get("https://jqueryui.com/droppable/")
    driver.switch_to.frame(driver.find_element(By.XPATH, "//iframe"))

    source = driver.find_element(By.ID, "draggable")
    # Move it somewhere else (offset so it won't land on target)
    ActionChains(driver).drag_and_drop_by_offset(source, 200, 0).perform()
    time.sleep(1)

    target = driver.find_element(By.ID, "droppable")
    assert "Dropped!" not in target.text, "Unexpectedly marked as Dropped!"
