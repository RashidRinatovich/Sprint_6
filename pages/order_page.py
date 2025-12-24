import allure
from selenium.webdriver import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Ввести имя: {firstname}")
    def send_firstname_field(self, firstname):
        self.send_keys_to_field(OrderPageLocators.FIRSTNAME_FIELD, firstname)

    @allure.step("Ввести фамилию: {lastname}")
    def send_lastname_field(self, lastname):
        self.send_keys_to_field(OrderPageLocators.LASTNAME_FIELD, lastname)

    @allure.step("Ввести адрес: {address}")
    def send_address_field(self, address):
        self.send_keys_to_field(OrderPageLocators.ADDRESS_FIELD, address)

    @allure.step("Выбрать станцию метро: {station}")
    def choose_station_option(self, station):
        self.click_button(OrderPageLocators.STATION_MENU)
        self.send_keys_to_field(OrderPageLocators.STATION_MENU, station)
        by, locator = OrderPageLocators.STATION_ITEM
        station_locator = (by, locator.format(station=station))
        self.click_element(station_locator)

    @allure.step("Ввести телефон: {phone}")
    def send_phone_field(self, phone):
        self.send_keys_to_field(OrderPageLocators.PHONE_FIELD, phone)

    @allure.step("Ввести дату аренды: {date}")
    def send_date_field(self, date):
        element = self.wait_for_visible(OrderPageLocators.DATE_MENU)
        element.clear()
        element.send_keys(date)
        element.send_keys(Keys.ENTER)

    @allure.step("Выбрать срок аренды: {duration}")
    def send_duration_field(self, duration):
        self.click_button(OrderPageLocators.DURATION_MENU_FIELD)
        by, locator = OrderPageLocators.DURATION_MENU_ITEM
        duration_locator = (by, locator.format(duration=duration))
        self.click_button(duration_locator)

    @allure.step("Выбрать цвет самоката: {color}")
    def choose_color(self, color):
        self.click_element(OrderPageLocators.COLOR[color])

    @allure.step("Ввести комментарий: {comments}")
    def send_comments_field(self, comments):
        self.send_keys_to_field(OrderPageLocators.COMMENT_FIELD, comments)

    @allure.step("Кликнуть на кнопку 'Заказать'")
    def click_order_button(self):
        self.click_button(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ, нажав 'Да'")
    def click_yes_button(self):
        self.click_button(OrderPageLocators.YES_BUTTON)

    @allure.step("Заполнить форму заказа")
    def fill_order_form(self, data):
        self.send_firstname_field(data["firstname"])
        self.send_lastname_field(data["lastname"])
        self.send_address_field(data["address"])
        self.choose_station_option(data["station"])
        self.send_phone_field(data["phone"])

        self.click_button(OrderPageLocators.NEXT_BUTTON)

        self.send_date_field(data["date"])
        self.send_duration_field(data["duration"])
        self.choose_color(data["color"])
        self.send_comments_field(data["comments"])
        self.click_order_button()

        self.click_yes_button()

    @allure.step("Проверить, что заказ подтверждён")
    def is_order_confirmed(self):
        return self.is_element_present(OrderPageLocators.ORDER_CONFIRMED_TITLE)