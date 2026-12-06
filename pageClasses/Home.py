from selenium.webdriver.common.by import By

from utilityClasses.UtilityFile import CommonFunction


class SwagLabHomePage:

    #1: declare variable/webelements as class variables with private access modifier
    __logoText="//div[@class='app_logo']"
    __backpackProductName="(//div[@class='inventory_item_name '])[1]"
    __allProducts="//div[@class='inventory_item_name ']"
    __backPackProductPrice="(//div[@class='inventory_item_price'])[1]"
    __allProductPrice="//div[@class='inventory_item_price']"
    __addToCart="(//button[text()='Add to cart'])[1]"
    __cartLink="//a[@class='shopping_cart_link']"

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

    def getBackpackProductPrice(self):
        price = self.driver.find_element(By.XPATH, self.__backPackProductPrice).text   #  $29.99
        price=price[1:]  # 29.99
        return price

    def getAllProductPrice(self):
        allProductPriceAddress=self.driver.find_elements(By.XPATH, self.__allProductPrice)

        totalPrice=0
        for eachProductPriceAddress in allProductPriceAddress:
            s1=eachProductPriceAddress.text     #   $29.99
            s1=s1[1:]                           #    29.99      remove $ sign from price
            s1=float(s1)                        #    29.99      convert string to float
            totalPrice=totalPrice+s1
        return totalPrice

    def clickOnAddToCartButton(self):
        self.driver.find_element(By.XPATH,self.__addToCart).click()

    def clickOnCartLink(self):
        self.driver.find_element(By.XPATH,self.__cartLink).click()


    def clickOnAddToCartByProductName(self, productName):
        # Generate dynamic XPath using the productName
        dynamicXPath = f"//div[text()='{productName}']//ancestor::div[@class='inventory_item_description']//button[text()='Add to cart']"
        # Click on the dynamically located element
        self.driver.find_element(By.XPATH, dynamicXPath).click()





