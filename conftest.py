from selenium import webdriver
from urls import BASE_URL
import pytest


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.get(BASE_URL)
    yield driver
    driver.quit()