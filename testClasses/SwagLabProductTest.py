import time

import pytest
from selenium import webdriver

from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage
from utilityClasses.UtilityFile import CommonFunction


class Test_SwagLabProduct:

    logger=CommonFunction.loggen()

    def test_TC3_veirfyProductName(self,setup,request):
        driver=setup
        CommonFunction.loginToApp(driver)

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
        CommonFunction.loginToApp(driver)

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


    def test_TC5_veirfyProductPrice(self, setup, request):
        driver = setup
        CommonFunction.loginToApp(driver)

        homeObj = SwagLabHomePage(driver)
        actPrice=float(homeObj.getBackpackProductPrice())                       # 29.99
        expPrice=float(CommonFunction.getDataFromExcel(5,1))       # 29.99
        if actPrice == expPrice:
            self.logger.info("--Act & Exp Product price match--")
            assert True
        else:
            self.logger.info("--Act & Exp Product price mismatch--")
            self.logger.info("--Act Result--" + str(actPrice))
            self.logger.info("--Exp Result--" + str(expPrice))
            CommonFunction.captureSS(driver, request.node.name)
            assert False

    @pytest.mark.product
    def test_TC6_veirfyTotalProductPrice(self, setup, request):
        driver = setup
        CommonFunction.loginToApp(driver)

        homeObj = SwagLabHomePage(driver)
        actTotalPrice=homeObj.getAllProductPrice()
        expTotalPrice=float(CommonFunction.getDataFromExcel(6,1))       # 29.99
        if actTotalPrice == expTotalPrice:
            self.logger.info("--Act & Exp Total Product price match--")
            assert True
        else:
            self.logger.info("--Act & Exp Total Product price mismatch--")
            self.logger.info("--Act Result--" + str(actTotalPrice))
            self.logger.info("--Exp Result--" + str(expTotalPrice))
            CommonFunction.captureSS(driver, request.node.name)
            assert False