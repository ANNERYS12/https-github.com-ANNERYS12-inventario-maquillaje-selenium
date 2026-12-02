from selenium.webdriver.common.by import By
from helpers import iniciar_sesion, ir_a


def abrir_formulario(driver):
    iniciar_sesion(driver)
    ir_a(driver, "Registrar", "/registrar")


def llenar_formulario(driver, nombre, categoria, precio, stock):
    if nombre:
        driver.find_element(By.ID, "nombre").send_keys(nombre)
    if categoria:
        driver.find_element(
            By.CSS_SELECTOR, f"button.chip[data-categoria='{categoria}']"
        ).click()
    if precio != "":
        driver.find_element(By.ID, "precio").send_keys(precio)
    if stock != "":
        driver.find_element(By.ID, "stock").send_keys(stock)
    driver.find_element(By.ID, "btn-guardar").click()


def test_hu03_cp01_camino_feliz(driver):
    abrir_formulario(driver)
    llenar_formulario(driver, "Labial mate rojo", "Labios", "350", "20")
    assert driver.find_element(By.ID, "titulo-exito").is_displayed()
    assert driver.find_element(By.ID, "conf-nombre").text == "Labial mate rojo"
    assert driver.find_element(By.ID, "conf-categoria").text == "Labios"
    assert driver.find_element(By.ID, "conf-precio").text == "350"
    assert driver.find_element(By.ID, "conf-stock").text == "20"


def test_hu03_cp02_negativa_campos_vacios(driver):
    abrir_formulario(driver)
    llenar_formulario(driver, "", "", "", "")
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Completa todos los campos" in mensaje
    assert len(driver.find_elements(By.ID, "titulo-exito")) == 0


def test_hu03_cp03_limites_precio_negativo(driver):
    abrir_formulario(driver)
    llenar_formulario(driver, "Base liquida", "Rostro", "-5", "10")
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "no pueden ser negativos" in mensaje
    assert len(driver.find_elements(By.ID, "titulo-exito")) == 0


def test_hu03_cp03_limites_precio_y_stock_en_cero(driver):
    abrir_formulario(driver)
    llenar_formulario(driver, "Muestra gratis", "Ojos", "0", "0")
    assert driver.find_element(By.ID, "titulo-exito").is_displayed()
    assert driver.find_element(By.ID, "conf-precio").text == "0"
    assert driver.find_element(By.ID, "conf-stock").text == "0"


def test_hu03_cp03_limites_nombre_solo_espacios(driver):
    abrir_formulario(driver)
    llenar_formulario(driver, "   ", "Uñas", "100", "5")
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Completa todos los campos" in mensaje
    assert len(driver.find_elements(By.ID, "titulo-exito")) == 0
