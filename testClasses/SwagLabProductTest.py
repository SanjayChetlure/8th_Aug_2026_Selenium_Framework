import time
from selenium import webdriver

from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage
from utilityClasses.UtilityFile import CommonFunction


class Test_SwagLabProduct:

    logger=CommonFunction.loggen()

    def test_TC3_veirfyProductName(self,setup,request):
        driver=setup

        loginObj = SwagLabLoginPage(driver)
        loginObj.enterUserName(CommonFunction.getAppCred("username"))
        self.logger.info("---Username Entered---")
        time.sleep(2)
        loginObj.enterPassword(CommonFunction.getAppCred("password"))
        self.logger.info("---Password Entered---")
        time.sleep(3)
        loginObj.clickOnLoginBtn()
        self.logger.info("---clicked on login button---")
        time.sleep(3)

        homeObj = SwagLabHomePage(driver)
        actProductName=homeObj.getBackpackProductName()
        expProductName=CommonFunction.getDataFromExcel(3,1)
        if actProductName==expProductName:
            self.logger.info("--Act & Exp Product name match--")
            assert True
        else:
            self.logger.info("--Act & Exp Product name mismatch--")
            CommonFunction.captureSS(driver, request.node.name)
            assert False

        time.sleep(2)
        driver.quit()

    def test_TC4_veirfyProductSize(self, setup, request):
        driver = setup

        loginObj = SwagLabLoginPage(driver)
        loginObj.enterUserName(CommonFunction.getAppCred("username"))
        self.logger.info("---Username Entered---")
        time.sleep(2)
        loginObj.enterPassword(CommonFunction.getAppCred("password"))
        self.logger.info("---Password Entered---")
        time.sleep(3)
        loginObj.clickOnLoginBtn()
        self.logger.info("---clicked on login button---")
        time.sleep(3)

        homeObj = SwagLabHomePage(driver)
        actProductSize=homeObj.getAllProductSize()
        expProductSize=CommonFunction.getDataFromExcel(4,1)
        if actProductSize==expProductSize:
            self.logger.info("--Act & Exp Product size match--")
            assert True
        else:
            self.logger.info("--Act & Exp Product size mismatch--")
            self.logger.info("--Act Result--"+str(actProductSize))
            self.logger.info("--Exp Result--"+ str(expProductSize))
            CommonFunction.captureSS(driver, request.node.name)
            assert False