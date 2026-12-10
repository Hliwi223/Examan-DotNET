from pages.LoginPage import LoginPage
from pages.TournoisPage import TournoisPage
from utilities.customLogger import LogGen


logger = LogGen.getLogger(__name__)


def test_tournament_route_redirects_anonymous_user_to_login(driver, base_url, wait_timeout):
    logger.info("Checking the anonymous-user guard on the tournaments route.")
    TournoisPage(driver, base_url, wait_timeout).open().wait_for_login_redirect()

    assert LoginPage(driver, base_url, wait_timeout).heading() == "Connexion"
