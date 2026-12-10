from pages.LoginPage import LoginPage
from pages.TournoisPage import TournoisPage
from utilities.customLogger import LogGen


logger = LogGen.getLogger(__name__)


def test_admin_login_displays_seeded_tournament(
    driver,
    base_url,
    wait_timeout,
    admin_credentials,
):
    email, password = admin_credentials
    logger.info("Checking the authenticated tournament-list flow.")

    LoginPage(driver, base_url, wait_timeout).open().login(email, password)
    tournaments = TournoisPage(driver, base_url, wait_timeout)
    tournaments.wait_for_tournament("Spring Cup 2026")

    assert tournaments.logged_in_user()
    assert "Spring Cup 2026" in tournaments.tournament_names()
