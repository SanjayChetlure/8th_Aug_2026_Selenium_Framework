from selenium.webdriver.common.by import By


class SwagLabCheckoutYourInfoPage:

    #1: declare variable/webelements as class variables with private access modifier
    __firstName = "//input[@id='first-name']"
    __lastName = "//input[@id='last-name']"
    __postalCode = "//input[@id='postal-code']"
    __continue = "//input[@id='continue']"


    #2: create constructor of class to initialize driver
    def __init__(self, driver):
        self.driver = driver

    #3: create methods to perform action on webelements

    def enterFirstname(self,fnValue):
        self.driver.find_element(By.XPATH,self.__firstName).send_keys(fnValue)

    def enterLastname(self, lnValue):
        self.driver.find_element(By.XPATH, self.__lastName).send_keys(lnValue)

    def enterPostalCode(self, postalCodeValue):
        self.driver.find_element(By.XPATH, self.__postalCode).send_keys(postalCodeValue)

    def clickOnContinuetButton(self):
        self.driver.find_element(By.XPATH,self.__continue).click()





