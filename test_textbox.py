import allure
from faker import Faker
from textbox_page import TextBoxPage

fake = Faker()

@allure.suite("Тестирование текстовых полей")
@allure.title("Проверка ввода и вывода данных в Text Box")
def test_text_box_submission(setup_driver):
    page = TextBoxPage(setup_driver)
    page.load_page()

    test_name = fake.name()
    test_email = fake.email()
    test_address = fake.address()

    page.fill_full_name(test_name)
    page.fill_email(test_email)
    page.fill_address(test_address)
    page.click_submit()

    assert page.get_output_name() == test_name
    assert page.get_output_email() == test_email