from selenium.webdriver.common.by import By
from helpers import (
    iniciar_sesion,
    registrar_producto,
    eliminar_producto,
    nombre_unico,
)


def test_hu06_cp01_camino_feliz(driver):
    nombre = nombre_unico("Producto a eliminar")
    iniciar_sesion(driver)
    registrar_producto(driver, nombre, "Rostro", "200", "8")
    assert len(driver.find_elements(By.XPATH, f"//td[normalize-space()='{nombre}']")) == 1

    eliminar_producto(driver, nombre)
    assert len(driver.find_elements(By.XPATH, f"//td[normalize-space()='{nombre}']")) == 0


def test_hu06_cp02_negativa_eliminar_uno_no_afecta_otro(driver):
    nombre_a = nombre_unico("Producto A")
    nombre_b = nombre_unico("Producto B")
    iniciar_sesion(driver)
    registrar_producto(driver, nombre_a, "Ojos", "50", "3")
    registrar_producto(driver, nombre_b, "Uñas", "60", "4")

    eliminar_producto(driver, nombre_a)
    assert len(driver.find_elements(By.XPATH, f"//td[normalize-space()='{nombre_a}']")) == 0
    assert len(driver.find_elements(By.XPATH, f"//td[normalize-space()='{nombre_b}']")) == 1


def test_hu06_cp03_limites_busqueda_vacia_tras_eliminar(driver):
    nombre = nombre_unico("Producto unico")
    iniciar_sesion(driver)
    registrar_producto(driver, nombre, "Labios", "0", "0")

    eliminar_producto(driver, nombre)
    buscador = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='Busca']")
    buscador.send_keys(nombre)
    mensaje = driver.find_element(
        By.XPATH, "//p[contains(., 'No hay productos para mostrar')]"
    )
    assert mensaje.is_displayed()
