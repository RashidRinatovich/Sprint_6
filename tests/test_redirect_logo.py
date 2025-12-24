import allure

from pages.main_page import MainPage
from urls import BASE_URL, DZEN_URL


@allure.epic("Редиректы и навигация")
@allure.feature("Проверка логотипов")
class TestRedirect:

    @allure.story("Проверка логотипа Скутера")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Клик по логотипу Скутера ведёт на главную страницу")
    @allure.description(
        "Проверяем, что при клике на логотип Скутера пользователь перенаправляется на главную страницу сайта.")
    def test_scooter_logo_redirects_to_homepage(self, driver):
        page = MainPage(driver)
        page.click_scooter_logo()
        assert page.is_url_equal(BASE_URL)

    @allure.story("Проверка логотипа Яндекса")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Клик по логотипу Яндекса открывает Dzen в новой вкладке")
    @allure.description(
        "Проверяем, что при клике на логотип Яндекса открывается сайт Dzen в новой вкладке, и заголовок страницы появляется.")
    def test_yandex_logo_redirects_to_dzen_in_new_tab(self, driver):
        page = MainPage(driver)
        page.click_yandex_logo_and_switch_to_new_tab()
        page.wait_for_dzen_title()
        assert page.is_url_contains(DZEN_URL)