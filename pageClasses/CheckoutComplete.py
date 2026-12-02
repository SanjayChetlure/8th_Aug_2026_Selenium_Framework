from selenium.webdriver.common.by import By


class SwagLabCheckoutCompletePage:

    #1: declare variable/webelements as class variables with private access modifier
    __orderPlacedMsg="//h2[@class='complete-header']"


    #2: create constructor of class to initialize driver
    def __init__(self, driver):
        self.driver = driver

    #3: create methods to perform action on webelements

    def getOrderPlacedMsg(self):
        msg=self.driver.find_element(By.XPATH,self.__orderPlacedMsg).text
        return msg





