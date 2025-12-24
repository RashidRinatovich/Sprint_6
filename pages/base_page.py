import allure
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Ожидание видимости элемента {locator}")
    def wait_for_visible(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    @allure.step("Ожидание присутствия элемента {locator}")
    def wait_for_presence(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.presence_of_element_located(locator)
        )

    @allure.step("Проверка видимости элемента {locator}")
    def is_element_visible(self, locator, timeout=15):
        try:
            self.wait_for_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка присутствия элемента {locator}")
    def is_element_present(self, locator):
        return bool(self.driver.find_elements(*locator))

    @allure.step("Ожидание кликабельности элемента {locator}")
    def wait_for_clickable(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    @allure.step("Скролл к элементу и ожидание видимости {locator}")
    def scroll_and_wait_visible(self, locator, timeout=15):
        element = self.wait_for_presence(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return self.wait_for_visible(locator, timeout)

    @allure.step("Клик по кнопке/элементу {locator}")
    def click_button(self, locator, timeout=15):
        self.scroll_and_wait_visible(locator, timeout)
        element = self.wait_for_clickable(locator, timeout)
        element.click()

    @allure.step("Клик по элементу {locator}")
    def click_element(self, locator, timeout=15):
        element = self.wait_for_visible(locator, timeout)
        element.click()

    @allure.step("Ввод текста '{text}' в поле {locator}")
    def send_keys_to_field(self, locator, text, timeout=15):
        element = self.wait_for_visible(locator, timeout)
        element.clear()
        element.send_keys(text)

    @allure.step("Проверка, что {url} равен URL")
    def is_url_equal(self, url):
        return self.driver.current_url.rstrip("/") == url.rstrip("/")

    @allure.step("Проверка, что {url} содержится в URL")
    def is_url_contains(self, url):
        return url in self.driver.current_url

    @allure.step("Получить количество открытых вкладок браузера")
    def get_number_of_tabs(self):
        return len(self.driver.window_handles)

    @allure.step("Переключение на последнюю вкладку браузера")
    def switch_to_last_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Ожидание появления в браузере новой вкладки")
    def wait_new_tab(self, initial_tabs, timeout=15):
        WebDriverWait(self.driver, timeout).until(lambda d: len(d.window_handles) > initial_tabs)