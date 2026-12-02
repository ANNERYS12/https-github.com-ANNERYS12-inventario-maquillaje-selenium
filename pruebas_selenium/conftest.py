import os
import pytest
from selenium import webdriver

URL_BASE = "http://localhost:4200"
CARPETA_CAPTURAS = os.path.join(os.path.dirname(__file__), "capturas")


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    d.maximize_window()
    d.implicitly_wait(5)
    yield d
    d.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()
    if reporte.when == "call" and "driver" in item.funcargs:
        os.makedirs(CARPETA_CAPTURAS, exist_ok=True)
        estado = "OK" if reporte.passed else "FALLO"
        ruta = os.path.join(CARPETA_CAPTURAS, f"{item.name}_{estado}.png")
        item.funcargs["driver"].save_screenshot(ruta)