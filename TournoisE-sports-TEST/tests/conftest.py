import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from utilities.customLogger import LogGen
from utilities.readProperties import ReadConfig


logger = LogGen.getLogger(__name__)


@pytest.fixture
def driver():
    browser_name = ReadConfig.getBrowser().lower()
    if browser_name == "edge":
        options = EdgeOptions()
        if ReadConfig.isHeadless():
            options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.accept_insecure_certs = True
        browser = webdriver.Edge(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        if ReadConfig.isHeadless():
            options.add_argument("-headless")
        options.accept_insecure_certs = True
        browser = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Unsupported test browser in Configurations/config.ini: {browser_name}")

    browser.set_window_size(1440, 1000)
    browser.set_page_load_timeout(ReadConfig.getWaitTimeout() * 2)
    logger.info("Started %s for the UI test.", browser_name)
    try:
        yield browser
    finally:
        browser.quit()
        logger.info("Closed %s after the UI test.", browser_name)


@pytest.fixture
def base_url():
    return ReadConfig.getApplicationURL()


@pytest.fixture
def admin_credentials():
    email, password = ReadConfig.getAdminCredentials()
    if not email or not password:
        pytest.skip(
            "Set ESPORT_E2E_ADMIN_EMAIL and ESPORT_E2E_ADMIN_PASSWORD "
            "to run the authenticated end-to-end test."
        )
    return email, password


@pytest.fixture
def wait_timeout():
    return ReadConfig.getWaitTimeout()
