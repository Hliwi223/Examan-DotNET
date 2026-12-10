from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as expected
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    email_id = "email"
    password_id = "password"
    submit_css = "button[type='submit']"
    heading_css = "h1"

    def __init__(self, driver, base_url, wait_timeout):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self):
        self.driver.get(f"{self.base_url}/login")
        self.wait.until(expected.visibility_of_element_located((By.ID, self.email_id)))
        return self

    def set_email(self, email):
        field = self.wait.until(expected.visibility_of_element_located((By.ID, self.email_id)))
        field.clear()
        field.send_keys(email)

    def set_password(self, password):
        field = self.wait.until(expected.visibility_of_element_located((By.ID, self.password_id)))
        field.clear()
        field.send_keys(password)

    def submit(self):
        self.wait.until(expected.element_to_be_clickable((By.CSS_SELECTOR, self.submit_css))).click()

    def heading(self):
        return self.wait.until(
            expected.visibility_of_element_located((By.CSS_SELECTOR, self.heading_css))
        ).text

    def submit_is_disabled(self):
        return self.wait.until(
            expected.presence_of_element_located((By.CSS_SELECTOR, self.submit_css))
        ).get_attribute("disabled") is not None

    def login(self, email, password):
        self.set_email(email)
        self.set_password(password)
        self.submit()
