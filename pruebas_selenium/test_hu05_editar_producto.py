from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from helpers import (
    iniciar_sesion,
    registrar_producto,
    abrir_edicion,
    reemplazar,
    nombre_unico,
)


def preparar_edicion(driver):
    nombre = nombre_unico("Producto editable")
    iniciar_sesion(driver)
    registrar_producto(driver, nombre, "Labios", "100", "10")
    abrir_edicion(driver, nombre)
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "btn-guardar-cambios"))
    )
    return nombre


def guardar_cambios(driver):
    driver.find_element(By.ID, "btn-guardar-cambios").click()


def test_hu05_cp01_camino_feliz(driver):
    nombre = preparar_edicion(driver)
    nuevo = nombre + " editado"
    reemplazar(driver.find_element(By.ID, "nombre"), nuevo)
    driver.find_element(By.CSS_SELECTOR, "button.chip[data-categoria='Ojos']").click()
    reemplazar(driver.find_element(By.ID, "precio"), "150")
    reemplazar(driver.find_element(By.ID, "stock"), "25")
    guardar_cambios(driver)

    assert driver.find_element(By.ID, "titulo-actualizado").is_displayed()
    assert driver.find_element(By.ID, "conf-nombre").text == nuevo
    assert driver.find_element(By.ID, "conf-categoria").text == "Ojos"
    assert driver.find_element(By.ID, "conf-precio").text == "150"
    assert driver.find_element(By.ID, "conf-stock").text == "25"

    driver.find_element(By.ID, "enlace-volver").click()
    WebDriverWait(driver, 5).until(EC.url_contains("/productos"))
    filas = driver.find_elements(By.XPATH, f"//td[normalize-space()='{nuevo}']")
    assert len(filas) == 1


def test_hu05_cp02_negativa_nombre_vacio(driver):
    preparar_edicion(driver)
    reemplazar(driver.find_element(By.ID, "nombre"), "")
    guardar_cambios(driver)
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Completa todos los campos" in mensaje
    assert len(driver.find_elements(By.ID, "titulo-actualizado")) == 0


def test_hu05_cp03_limites_precio_negativo(driver):
    preparar_edicion(driver)
    reemplazar(driver.find_element(By.ID, "precio"), "-5")
    guardar_cambios(driver)
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "no pueden ser negativos" in mensaje
    assert len(driver.find_elements(By.ID, "titulo-actualizado")) == 0


def test_hu05_cp03_limites_precio_y_stock_en_cero(driver):
    preparar_edicion(driver)
    reemplazar(driver.find_element(By.ID, "precio"), "0")
    reemplazar(driver.find_element(By.ID, "stock"), "0")
    guardar_cambios(driver)
    assert driver.find_element(By.ID, "titulo-actualizado").is_displayed()
    assert driver.find_element(By.ID, "conf-precio").text == "0"
    assert driver.find_element(By.ID, "conf-stock").text == "0"


def test_hu05_cp03_limites_stock_vacio(driver):
    preparar_edicion(driver)
    reemplazar(driver.find_element(By.ID, "stock"), "")
    guardar_cambios(driver)
    mensaje = driver.find_element(By.ID, "mensaje-error").text
    assert "Completa todos los campos" in mensaje
    assert len(driver.find_elements(By.ID, "titulo-actualizado")) == 0
