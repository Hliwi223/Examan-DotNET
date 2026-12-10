from selenium.webdriver.common.by import By

from pages.LoginPage import LoginPage
from pages.RegisterPage import RegisterPage
from utilities.customLogger import LogGen


logger = LogGen.getLogger(__name__)


def test_registration_form_is_labeled_and_requires_fields(driver, base_url, wait_timeout):
    logger.info("Checking registration labels and required-field validation.")
    page = RegisterPage(driver, base_url, wait_timeout).open()

    assert driver.find_element(By.CSS_SELECTOR, "h1").text == "Inscription"
    for field_id, label in (
        ("pseudo", "Pseudo"),
        ("email", "Email"),
        ("password", "Mot de passe"),
        ("confirmPassword", "Confirmer le mot de passe"),
    ):
        assert driver.find_element(By.CSS_SELECTOR, f"label[for='{field_id}']").text == label
    assert page.submit_is_disabled()


def test_registration_form_displays_password_mismatch(driver, base_url, wait_timeout):
    logger.info("Checking password confirmation validation on the registration form.")
    page = RegisterPage(driver, base_url, wait_timeout).open()
    page.set_field("pseudo", "TestPlayer")
    page.set_field("email", "player@example.test")
    page.set_field("password", "Valid1!")
    page.set_field("confirm_password", "Different1!")

    assert page.mismatch_message_is_visible()
    assert page.submit_is_disabled()


def test_registration_page_links_back_to_login(driver, base_url, wait_timeout):
    logger.info("Checking navigation from registration to login.")
    RegisterPage(driver, base_url, wait_timeout).open().login_link().click()

    assert LoginPage(driver, base_url, wait_timeout).heading() == "Connexion"
