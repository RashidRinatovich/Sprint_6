import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @staticmethod
    def get_question_locator_by_index(index):
        by, locator = MainPageLocators.QUESTION
        return by, locator.format(index=index)

    @staticmethod
    def get_answer_locator_by_index(index):
        by, locator = MainPageLocators.ANSWER
        return by, locator.format(index=index)

    @staticmethod
    def get_question_locator_by_text(question_text):
        by, locator = MainPageLocators.QUESTION_BY_TEXT
        return by, locator.format(question_text=question_text)

    @staticmethod
    def get_answer_locator_by_question(question_text):
        by, locator = MainPageLocators.ANSWER_BY_QUESTION
        return by, locator.format(question_text=question_text)

    @allure.step("Открыть вопрос по индексу {index}")
    def open_question(self, index, timeout=15):
        locator = self.get_question_locator_by_index(index)
        self.scroll_and_wait_visible(locator, timeout).click()

    @allure.step("Получить текст вопроса по индексу {index}")
    def get_question_text_by_index(self, index, timeout=15):
        locator = self.get_question_locator_by_index(index)
        element = self.wait_for_visible(locator, timeout)
        return element.text

    @allure.step("Получить текст ответа на вопрос '{question_text}'")
    def get_answer_text_by_question(self, question_text, timeout=15):
        locator = self.get_answer_locator_by_question(question_text)
        element = self.wait_for_visible(locator, timeout)
        return element.text

    @allure.step("Кликнуть на кнопку заказа (точка входа: {entry_point})")
    def click_order_button(self, entry_point):
        self.click_button(MainPageLocators.ORDER_BUTTONS[entry_point])

    @allure.step("Кликнуть на логотип Яндекса и переключиться на новую вкладку")
    def click_yandex_logo_and_switch_to_new_tab(self, timeout=15):
        initial_tabs = self.get_number_of_tabs()
        self.click_element(MainPageLocators.YANDEX_LOGO)
        self.wait_new_tab(initial_tabs, timeout)
        self.switch_to_last_tab()

    @allure.step("Кликнуть на логотип Скутера")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Дождаться появления заголовка Dzen")
    def wait_for_dzen_title(self):
        self.wait_for_presence(MainPageLocators.DZEN_TITLE, timeout=20)