import pytest
from selenium import webdriver

from utilityClasses.UtilityFile import CommonFunction

#previous code
# @pytest.fixture()
# def setup():
#     driver = webdriver.Edge()
#     driver.maximize_window()
#     driver.implicitly_wait(5)
#     driver.get(CommonFunction.getAppCred("URL"))
#     return driver

#update setup fixture with parameterization
@pytest.fixture
def setup(browserName):
   if browserName == "chrome":
       driver=webdriver.Chrome()
       driver.maximize_window()
       driver.implicitly_wait(5)
       driver.get(CommonFunction.getAppCred("URL"))
       return driver
   elif browserName=="edge":
       driver=webdriver.Edge()
       driver.maximize_window()
       driver.implicitly_wait(5)
       driver.get(CommonFunction.getAppCred("URL"))
       return driver
   elif browserName=="firefox":
       driver=webdriver.Firefox()
       driver.maximize_window()
       driver.implicitly_wait(5)
       driver.get(CommonFunction.getAppCred("URL"))
       return driver
   else:
       raise ValueError(f"Unsupported browser: {browserName}")


#set default browser
def pytest_addoption(parser):
   parser.addoption("--browserName", action="store", default="firefox")


#get browser name from cmd line
@pytest.fixture()
def browserName(request):
  return request.config.getoption("--browserName")



@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
   metadata['Project Name'] = 'Swag Labs'
   metadata['Module Name'] = 'Login'
   metadata['Tester Name'] = 'Sanjay'
