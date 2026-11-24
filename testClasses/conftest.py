import pytest
from selenium import webdriver

from utilityClasses.UtilityFile import CommonFunction


@pytest.fixture()
def setup():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.get(CommonFunction.getAppCred("URL"))
    return driver