from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from conftest import URL_BASE
from selenium.common.exceptions import TimeoutException


def hacer_login(driver, usuario, clave):
    driver.get(URL_BASE + "/login")
    driver.find_element(By.ID, "usuario").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    driver.find_element(By.ID, "btn-login").click()
    WebDriverWait(driver, 5).until(EC.url_contains("/productos"))


def cerrar_sesion(driver):
    icono = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "icono-perfil"))
    )
    boton = None
    for _ in range(3):
        try:
            zona = driver.find_element(By.TAG_NAME, "main")
            ActionChains(driver).move_to_element(zona).move_to_element(icono).perform()
            boton = WebDriverWait(driver, 3).until(
                EC.visibility_of_element_located((By.ID, "btn-cerrar-sesion"))
            )
            break
        except TimeoutException:
            continue
    assert boton is not None, "El menú de cerrar sesión no se desplegó"
    boton.click()
    WebDriverWait(driver, 5).until(EC.url_contains("/login"))


def test_hu02_cp01_camino_feliz(driver):
    hacer_login(driver, "admin", "12345")
    cerrar_sesion(driver)
    assert "/login" in driver.current_url
    assert len(driver.find_elements(By.ID, "icono-perfil")) == 0


def test_hu02_cp02_negativa_volver_atras_sin_sesion(driver):
    hacer_login(driver, "admin", "12345")
    cerrar_sesion(driver)
    driver.back()
    WebDriverWait(driver, 5).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url
    assert len(driver.find_elements(By.ID, "icono-perfil")) == 0


def test_hu02_cp03_limites_login_sin_icono_ni_menu(driver):
    driver.get(URL_BASE + "/login")
    assert len(driver.find_elements(By.ID, "icono-perfil")) == 0
    assert len(driver.find_elements(By.ID, "btn-cerrar-sesion")) == 0
    assert len(driver.find_elements(By.TAG_NAME, "nav")) == 0
