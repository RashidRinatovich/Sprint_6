import allure
import pytest

from data import order_data
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.epic("Оформление заказа самоката")
@allure.feature("Позитивный сценарий заказа")
class TestOrder:

    @allure.story("Заказ через хедер и футер")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Оформление заказа самоката (точка входа: {entry_point})")
    @allure.description(
        "Проверка полного позитивного сценария заказа самоката через {entry_point} кнопку на главной странице."
    )
    @pytest.mark.parametrize("entry_point", ["top", "bottom"])
    @pytest.mark.parametrize("data", order_data)
    def test_order_scooter_positive_flow(self, driver, entry_point, data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.click_order_button(entry_point)
        order_page.fill_order_form(data)
        assert order_page.is_order_confirmed()