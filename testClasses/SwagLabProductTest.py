import time

import pytest
from selenium import webdriver

from pageClasses.CheckoutComplete import SwagLabCheckoutCompletePage
from pageClasses.CheckoutOverview import SwagLabCheckoutOverviewPage
from pageClasses.CheckoutYouInfo import SwagLabCheckoutYourInfoPage
from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage
from pageClasses.YourCart import SwagLabYouCartPage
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

    @pytest.mark.product
    def test_TC7_E2E_Floew(self, setup, request):
        driver = setup
        CommonFunction.loginToApp(driver)

        homeObj = SwagLabHomePage(driver)
        time.sleep(2)
        homeObj.clickOnAddToCartButton()
        time.sleep(2)
        homeObj.clickOnCartLink()
        time.sleep(2)

        yourCart=SwagLabYouCartPage(driver)
        yourCart.clickOnCheckoutButton()
        time.sleep(2)

        checkoutYourInfo=SwagLabCheckoutYourInfoPage(driver)
        checkoutYourInfo.enterFirstname(CommonFunction.getDataFromExcel(7,1))
        checkoutYourInfo.enterLastname(CommonFunction.getDataFromExcel(7,2))
        checkoutYourInfo.enterPostalCode(CommonFunction.getDataFromExcel(7,3))
        time.sleep(3)
        checkoutYourInfo.clickOnContinuetButton()
        time.sleep(2)

        checkoutOverview=SwagLabCheckoutOverviewPage(driver)
        checkoutOverview.clickOnFinishButton()
        time.sleep(2)

        checkoutComplete=SwagLabCheckoutCompletePage(driver)
        actOrderPlacedMsg=checkoutComplete.getOrderPlacedMsg()
        expOrderPlacedMsg=CommonFunction.getDataFromExcel(7,4)
        if actOrderPlacedMsg == expOrderPlacedMsg:
            self.logger.info("--Act & Exp Order placed msg match--")
            assert True
        else:
            self.logger.info("--Act & Exp Order placed msg mismatch--")
            self.logger.info("--Act Result--" + str(actOrderPlacedMsg))
            self.logger.info("--Exp Result--" + str(expOrderPlacedMsg))
            CommonFunction.captureSS(driver, request.node.name)
            assert False




    def test_TC7_E2E_Floew(self, setup, request):
        driver = setup
        CommonFunction.loginToApp(driver)

        homeObj = SwagLabHomePage(driver)
        time.sleep(2)
        pn=CommonFunction.getDataFromExcel(8,1)
        homeObj.clickOnAddToCartByProductName(pn)






