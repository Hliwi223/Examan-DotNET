from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as expected
from selenium.webdriver.support.ui import WebDriverWait


class RegisterPage:
    fields = {
        "pseudo": "pseudo",
        "email": "email",
        "password": "password",
        "confirm_password": "confirmPassword",
    }
    submit_css = "button[type='submit']"

    def __init__(self, driver, base_url, wait_timeout):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self):
        self.driver.get(f"{self.base_url}/register")
        self.wait.until(expected.visibility_of_element_located((By.ID, "pseudo")))
        return self

    def set_field(self, field_name, value):
        field = self.wait.until(
            expected.visibility_of_element_located((By.ID, self.fields[field_name]))
        )
        field.clear()
        field.send_keys(value)
        if field_name == "confirm_password":
            field.send_keys(Keys.TAB)

    def submit_is_disabled(self):
        return self.wait.until(
            expected.presence_of_element_located((By.CSS_SELECTOR, self.submit_css))
        ).get_attribute("disabled") is not None

    def mismatch_message_is_visible(self):
        return self.wait.until(
            expected.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Les mots de passe ne correspondent pas.']")
            )
        ).is_displayed()

    def login_link(self):
        return self.wait.until(
            expected.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/login']"))
        )
