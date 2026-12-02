from selenium.webdriver.common.by import By


class SwagLabYouCartPage:

    #1: declare variable/webelements as class variables with private access modifier
    __checkoutBtn="//button[text()='Checkout']"


    #2: create constructor of class to initialize driver
    def __init__(self, driver):
        self.driver = driver

    #3: create methods to perform action on webelements

    def clickOnCheckoutButton(self):
        self.driver.find_element(By.XPATH,self.__checkoutBtn).click()





