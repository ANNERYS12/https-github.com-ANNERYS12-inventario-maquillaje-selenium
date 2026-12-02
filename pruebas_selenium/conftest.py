import os
import time
import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

URL_BASE = "http://localhost:4200"
CARPETA_CAPTURAS = os.path.join(os.path.dirname(__file__), "capturas")


@pytest.fixture(scope="session")
def driver():
    d = None
    for intento in range(5):
        try:
            d = webdriver.Chrome()
            break
        except WebDriverException:
            time.sleep(3)
    if d is None:
        pytest.fail("No se pudo iniciar Chrome después de 5 intentos")
    d.maximize_window()
    d.implicitly_wait(5)
    yield d
    d.quit()


@pytest.fixture(autouse=True)
def limpiar_estado(driver):
    driver.get(URL_BASE)
    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
    yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()
    if reporte.when == "call" and "driver" in item.funcargs:
        os.makedirs(CARPETA_CAPTURAS, exist_ok=True)
        estado = "OK" if reporte.passed else "FALLO"
        ruta = os.path.join(CARPETA_CAPTURAS, f"{item.name}_{estado}.png")
        item.funcargs["driver"].save_screenshot(ruta)
