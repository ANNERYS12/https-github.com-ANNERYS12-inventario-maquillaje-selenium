from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from conftest import URL_BASE


def iniciar_sesion(driver, usuario="admin", clave="12345"):
    driver.get(URL_BASE + "/login")
    driver.find_element(By.ID, "usuario").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    driver.find_element(By.ID, "btn-login").click()
    WebDriverWait(driver, 5).until(EC.url_contains("/productos"))


def ir_a(driver, texto_enlace, fragmento_url):
    driver.find_element(By.LINK_TEXT, texto_enlace).click()
    WebDriverWait(driver, 5).until(EC.url_contains(fragmento_url))
