import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from utils.logger import get_logger

logger = get_logger("Conftest")

@pytest.fixture(scope="function")
def driver(request):
    logger.info("Iniciando navegador Firefox...")
    options = Options()
    options.set_preference("browser.shell.checkDefaultBrowser", False)
    options.set_preference("browser.startup.homepage_override.mstone", "ignore")

    browser = webdriver.Firefox(options=options)
    browser.maximize_window()
    browser.implicitly_wait(5)

    yield browser

    # Captura automática si el test falla
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"screenshots/{request.node.name}_{timestamp}.png"
        browser.save_screenshot(file_name)
        logger.error(f"Test fallido. Captura guardada en: {file_name}")

    logger.info("Cerrando navegador Firefox...")
    browser.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)