from selenium.webdriver.common.by import By


class OrderPageLocators:
    FIRSTNAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    LASTNAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    STATION_MENU = (By.XPATH, "//input[@placeholder='* Станция метро']")
    STATION_ITEM = (By.XPATH, "//div[text()='{station}']")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    DATE_MENU = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DATE_ITEM = (By.XPATH, "//div[contains(@class, 'react-datepicker__day') and text()='{date}']")
    DURATION_MENU_FIELD = (By.XPATH, "//span[@class='Dropdown-arrow']")
    DURATION_MENU_ITEM = (By.XPATH, "//div[@class='Dropdown-option' and text()='{duration}']")
    COLOR = {
        "чёрный жемчуг": (By.XPATH, "//input[@id='black']"),
        "серая безысходность": (By.XPATH, "//input[@id='grey']")
    }
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]/button[text()='Заказать']")

    WANT_TO_ORDER_TITLE = (By.XPATH, "//div[text()='Хотите оформить заказ?']")
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")

    ORDER_CONFIRMED_TITLE = (By.XPATH, "//div[text()='Заказ оформлен']")