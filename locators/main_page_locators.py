from selenium.webdriver.common.by import By


class MainPageLocators:
    IMPORTANT_QUESTIONS_TITLE = (
        By.XPATH,
        "//div[contains(@class, 'Home_SubHeader') and "
        "normalize-space(text())='Вопросы о важном']")
    QUESTION = (By.XPATH, "//div[@id='accordion__heading-{index}']")
    ANSWER = (By.XPATH, "//div[@id='accordion__panel-{index}' and not(@hidden)]")
    QUESTION_BY_TEXT = (By.XPATH, "//div[@class='accordion__button' and text() = '{question_text}']")
    ANSWER_BY_QUESTION = (
        By.XPATH,
        "//div[@class='accordion__button' and text()='{question_text}']"
        "/ancestor::div[@data-accordion-component='AccordionItem']"
        "//div[@class='accordion__panel']/p"
    )

    ORDER_BUTTONS = {
        "top": (By.XPATH, "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']"),
        "bottom": (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']"),
    }
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__')]")
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__')]")
    DZEN_TITLE = (By.XPATH, "//title[contains(text(), 'Дзен')]")