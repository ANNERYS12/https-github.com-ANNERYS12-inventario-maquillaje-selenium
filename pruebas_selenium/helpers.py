import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from conftest import URL_BASE
from selenium.common.exceptions import TimeoutException


def iniciar_sesion(driver, usuario="admin", clave="12345"):
    driver.get(URL_BASE + "/login")
    driver.find_element(By.ID, "usuario").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    driver.find_element(By.ID, "btn-login").click()
    WebDriverWait(driver, 5).until(EC.url_contains("/productos"))


def ir_a(driver, texto_enlace, fragmento_url):
    driver.find_element(By.LINK_TEXT, texto_enlace).click()
    WebDriverWait(driver, 5).until(EC.url_contains(fragmento_url))

def nombre_unico(base):
    return f"{base} {int(time.time() * 1000) % 1000000}"


def reemplazar(elemento, texto):
    elemento.send_keys(Keys.CONTROL, "a")
    elemento.send_keys(Keys.BACKSPACE)
    if texto != "":
        elemento.send_keys(texto)


def registrar_producto(driver, nombre, categoria, precio, stock):
    ir_a(driver, "Registrar", "/registrar")
    driver.find_element(By.ID, "nombre").send_keys(nombre)
    driver.find_element(
        By.CSS_SELECTOR, f"button.chip[data-categoria='{categoria}']"
    ).click()
    driver.find_element(By.ID, "precio").send_keys(precio)
    driver.find_element(By.ID, "stock").send_keys(stock)
    driver.find_element(By.ID, "btn-guardar").click()
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "titulo-exito"))
    )
    driver.find_element(By.ID, "enlace-ver-productos").click()
    WebDriverWait(driver, 5).until(EC.url_contains("/productos"))


def abrir_edicion(driver, nombre):
    xpath = (
        f"//tr[td[normalize-space()='{nombre}']]"
        "//a[contains(normalize-space(), 'Editar')]"
    )
    driver.find_element(By.XPATH, xpath).click()
    WebDriverWait(driver, 5).until(EC.url_contains("/editar/"))

def aceptar_alerta_si_existe(driver):
    try:
        WebDriverWait(driver, 2).until(EC.alert_is_present())
        driver.switch_to.alert.accept()
    except TimeoutException:
        pass


def eliminar_producto(driver, nombre):
    xpath_fila = f"//tr[td[normalize-space()='{nombre}']]"
    driver.find_element(
        By.XPATH, xpath_fila + "//button[contains(@class, 'peligro')]"
    ).click()
    aceptar_alerta_si_existe(driver)
    WebDriverWait(driver, 5).until(
        EC.invisibility_of_element_located((By.XPATH, xpath_fila))
    )
