import allure
import pytest

from pages.main_page import MainPage


@allure.epic("Вопросы о важном")
@allure.feature("Проверка вопросов и ответов")
class TestImportantQuestions:

    @allure.story("Вопросы и ответы по индексу")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Проверка, что вопрос и ответ совпадают по индексу {index}")
    @allure.description("Открываем вопрос по индексу и проверяем, что соответствующий ответ виден на странице.")
    @pytest.mark.parametrize("index", [0, 1, 2, 3, 4, 5, 6, 7])
    def test_questions_and_answers_have_same_index(self, driver, index):
        """Проверка совпадения индексов вопросов и ответов."""
        page = MainPage(driver)
        page.open_question(index)
        answer_locator = page.get_answer_locator_by_index(index)
        assert page.is_element_visible(answer_locator)

    @allure.story("Проверка текста вопросов")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Проверка текста вопроса по индексу {index}")
    @allure.description("Сравниваем текст вопроса на странице с ожидаемым текстом.")
    @pytest.mark.parametrize(
        "index, question_text",
        [
            [0, "Сколько это стоит? И как оплатить?"],
            [1, "Хочу сразу несколько самокатов! Так можно?"],
            [2, "Как рассчитывается время аренды?"],
            [3, "Можно ли заказать самокат прямо на сегодня?"],
            [4, "Можно ли продлить заказ или вернуть самокат раньше?"],
            [5, "Вы привозите зарядку вместе с самокатом?"],
            [6, "Можно ли отменить заказ?"],
            [7, "Я жизу за МКАДом, привезёте?"]
        ]
    )
    def test_correct_question_text_by_index(self, driver, index, question_text):
        """Проверка корректности текста вопросов."""
        page = MainPage(driver)
        page.get_question_text_by_index(index)
        page.get_question_text_by_index(index)
        assert page.get_question_text_by_index(index) == question_text

    @allure.story("Проверка текста ответов")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Проверка соответствия текста ответа на вопрос '{question_text}'")
    @allure.description("Открываем вопрос по тексту и проверяем, что отображается корректный ответ.")
    @pytest.mark.parametrize(
        "question_text, answer_text",
        [
            ["Сколько это стоит? И как оплатить?",
             "Сутки — 400 рублей. Оплата курьеру — наличными или картой."],
            ["Хочу сразу несколько самокатов! Так можно?",
             "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."],
            ["Как рассчитывается время аренды?",
             "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."],
            ["Можно ли заказать самокат прямо на сегодня?",
             "Только начиная с завтрашнего дня. Но скоро станем расторопнее."],
            ["Можно ли продлить заказ или вернуть самокат раньше?",
             "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."],
            ["Вы привозите зарядку вместе с самокатом?",
             "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."],
            ["Можно ли отменить заказ?",
             "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."],
            ["Я жизу за МКАДом, привезёте?",
             "Да, обязательно. Всем самокатов! И Москве, и Московской области."]
        ]
    )
    def test_questions_have_correct_text(self, driver, question_text, answer_text):
        """Проверка соответствия вопросам текста ответов."""
        page = MainPage(driver)
        page.scroll_and_wait_visible(page.get_question_locator_by_text(question_text)).click()
        assert page.get_answer_text_by_question(question_text) == answer_text