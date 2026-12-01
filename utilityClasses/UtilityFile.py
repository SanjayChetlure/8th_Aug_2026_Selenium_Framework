import logging
import time
from datetime import datetime
import configparser
import openpyxl

from pageClasses.Login import SwagLabLoginPage


class CommonFunction:

    #Author Name: Sanjay
    # This method is used to capture the screenshot of the current page and save it in the Screenshots folder with the test name and current date & time.
    @staticmethod
    def captureSS(driver, test_name):
        # Current date & time
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        # Screenshot file name
        screenshot_path = f".\\Screenshots\\{test_name}_{current_time}.png"

        driver.save_screenshot(screenshot_path)

    #this method is use to get data from ini file
    @staticmethod
    def getAppCred(key):
        config = configparser.RawConfigParser()              # create object of RawConfigParser class
        config.read(".\\ConfigurationFiles\\config.ini")        #
        value = config.get("App_Credentials", key)
        return value


    @staticmethod
    def getAppURL():
        config = configparser.RawConfigParser()        #objName=moduleName.className()
        config.read(".\\ConfigurationFiles\\config.ini")        #
        value = config.get("App_Credentials", "URL")
        return value

    @staticmethod
    def getAppUN():
        config = configparser.RawConfigParser()
        config.read(".\\ConfigurationFiles\\config.ini")  #
        value = config.get("App_Credentials", "username")
        return value

    @staticmethod
    def getAppPWD():
        config = configparser.RawConfigParser()
        config.read(".\\ConfigurationFiles\\config.ini")  #
        value = config.get("App_Credentials", "password")
        return value

    @staticmethod
    def loggen():
        # Generate filename with current date & time -> convert to string
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_filename = f".\\Logs\\SwagLabLogs_{current_time}.log"

        # The f stands for formatted string literal (also called an f-string)

        logging.basicConfig(filename=log_filename,
                format='%(asctime)s: %(levelname)s: %(message)s',
                datefmt="%Y-%m-%d %H:%M:%S",
                force=True)

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger          #returns loggers object

    @staticmethod
    def getDataFromExcel(rowIndex,colIndex):
        workbook = openpyxl.load_workbook(".\TestData\SwagLab1.xlsx")
        sheet = workbook['Sheet1']

        cellValue = sheet.cell(rowIndex, colIndex).value
        return cellValue

    @staticmethod
    def loginToApp(driver):
        logger=CommonFunction.loggen()
        loginObj = SwagLabLoginPage(driver)
        loginObj.enterUserName(CommonFunction.getAppCred("username"))
        logger.info("---Username Entered---")
        time.sleep(2)
        loginObj.enterPassword(CommonFunction.getAppCred("password"))
        logger.info("---Password Entered---")
        time.sleep(3)
        loginObj.clickOnLoginBtn()
        logger.info("---clicked on login button---")
        time.sleep(3)

