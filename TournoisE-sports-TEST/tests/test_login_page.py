from selenium.webdriver.common.by import By

from pages.LoginPage import LoginPage
from utilities.customLogger import LogGen


logger = LogGen.getLogger(__name__)


def test_login_form_is_labeled_and_requires_credentials(driver, base_url, wait_timeout):
    logger.info("Checking the login page fields and empty-form validation.")
    page = LoginPage(driver, base_url, wait_timeout).open()

    assert page.heading() == "Connexion"
    assert driver.find_element(By.ID, "email").get_attribute("type") == "email"
    assert driver.find_element(By.CSS_SELECTOR, "label[for='email']").text == "Email"
    assert driver.find_element(By.ID, "password").get_attribute("type") == "password"
    assert driver.find_element(By.CSS_SELECTOR, "label[for='password']").text == "Mot de passe"
    assert page.submit_is_disabled()


def test_login_form_rejects_malformed_email(driver, base_url, wait_timeout):
    logger.info("Checking that malformed email keeps login submission disabled.")
    page = LoginPage(driver, base_url, wait_timeout).open()
    page.set_email("not-an-email")
    page.set_password("AnyPassword123!")

    assert page.submit_is_disabled()


def test_login_form_enables_submission_for_valid_fields(driver, base_url, wait_timeout):
    logger.info("Checking that valid login fields enable submission without sending credentials.")
    page = LoginPage(driver, base_url, wait_timeout).open()
    page.set_email("player@example.test")
    page.set_password("AnyPassword123!")

    assert not page.submit_is_disabled()
