from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as expected
from selenium.webdriver.support.ui import WebDriverWait


class TournoisPage:
    tournament_heading_css = ".tournoi-card h2"
    user_info_css = ".user-info"

    def __init__(self, driver, base_url, wait_timeout):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self):
        self.driver.get(f"{self.base_url}/tournois")
        return self

    def wait_for_login_redirect(self):
        self.wait.until(expected.url_contains("/login"))
        self.wait.until(expected.visibility_of_element_located((By.CSS_SELECTOR, "h1")))
        return self

    def wait_for_tournament(self, name):
        self.wait.until(
            lambda driver: any(
                name in heading.text
                for heading in driver.find_elements(By.CSS_SELECTOR, self.tournament_heading_css)
            )
        )
        return self

    def tournament_names(self):
        self.wait.until(
            expected.presence_of_element_located((By.CSS_SELECTOR, self.tournament_heading_css))
        )
        return [
            heading.text
            for heading in self.driver.find_elements(By.CSS_SELECTOR, self.tournament_heading_css)
        ]

    def logged_in_user(self):
        return self.wait.until(
            expected.visibility_of_element_located((By.CSS_SELECTOR, self.user_info_css))
        ).text
