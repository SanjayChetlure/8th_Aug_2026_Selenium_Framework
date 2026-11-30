from selenium.webdriver.common.by import By


class SwagLabHomePage:

    #1: declare variable/webelements as class variables with private access modifier
    __logoText="//div[@class='app_logo']"
    __backpackProductName="(//div[@class='inventory_item_name '])[1]"
    __allProducts="//div[@class='inventory_item_name ']"


    #2: create constructor of class to initialize driver
    def __init__(self, driver):
        self.driver = driver

    #3: create methods to perform action on webelements

    def getLogoText(self):
        actLogoText=self.driver.find_element(By.XPATH, self.__logoText).text
        return actLogoText

    def getBackpackProductName(self):
        actProductName=self.driver.find_element(By.XPATH,self.__backpackProductName).text
        return actProductName

    def getAllProductSize(self):
        allProductsAddress=self.driver.find_elements(By.XPATH,self.__allProducts)
        productSize=len(allProductsAddress)
        return productSize


