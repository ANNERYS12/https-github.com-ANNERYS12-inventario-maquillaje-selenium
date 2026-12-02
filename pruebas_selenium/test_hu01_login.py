from selenium.webdriver.common.by import By
from conftest import URL_BASE


def hacer_login(driver, usuario, clave):
    driver.get(URL_BASE + "/login")
    driver.find_element(By.ID, "usuario").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    driver.find_element(By.ID, "btn-login").click()


def test_hu01_cp01_camino_feliz(driver):
    hacer_login(driver, "admin", "12345")
    assert "/productos" in driver.current_url


def test_hu01_cp02_negativa_clave_incorrecta(driver):
    hacer_login(driver, "admin", "clave_mala")
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Usuario o contraseña incorrectos" in mensaje
    assert "/login" in driver.current_url


def test_hu01_cp03_limites_campos_vacios(driver):
    hacer_login(driver, "", "")
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Debe completar usuario y contraseña" in mensaje


def test_hu01_cp03_limites_textos_largos(driver):
    hacer_login(driver, "a" * 200, "b" * 200)
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Usuario o contraseña incorrectos" in mensaje


def test_hu01_cp04_ruta_protegida_sin_sesion(driver):
    driver.get(URL_BASE + "/productos")
    assert "/login" in driver.current_url