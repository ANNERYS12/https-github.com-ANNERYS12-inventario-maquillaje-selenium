from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from helpers import iniciar_sesion, ir_a

ENLACE_LISTADO = "Productos"


def crear_producto(driver, nombre, categoria, precio="100", stock="5"):
    ir_a(driver, "Registrar", "/registrar")
    driver.find_element(By.ID, "nombre").send_keys(nombre)
    driver.find_element(
        By.CSS_SELECTOR, f"button.chip[data-categoria='{categoria}']"
    ).click()
    driver.find_element(By.ID, "precio").send_keys(precio)
    driver.find_element(By.ID, "stock").send_keys(stock)
    driver.find_element(By.ID, "btn-guardar").click()
    assert driver.find_element(By.ID, "titulo-exito").is_displayed()
    ir_a(driver, ENLACE_LISTADO, "/productos")


def preparar_inventario(driver):
    iniciar_sesion(driver)
    crear_producto(driver, "Labial mate rojo", "Labios")
    crear_producto(driver, "Base liquida", "Rostro")


def nombres_en_tabla(driver):
    driver.implicitly_wait(0)
    try:
        celdas = driver.find_elements(By.CSS_SELECTOR, "table tbody tr td:nth-child(2)")
        return [c.text for c in celdas]
    finally:
        driver.implicitly_wait(5)


def esperar_que(driver, condicion):
    try:
        WebDriverWait(driver, 3).until(lambda d: condicion(nombres_en_tabla(d)))
    except TimeoutException:
        pass
    return nombres_en_tabla(driver)


def buscar(driver, texto):
    campo = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='Busca']")
    campo.send_keys(Keys.CONTROL, "a")
    campo.send_keys(Keys.BACKSPACE)
    if texto:
        campo.send_keys(texto)


def mensaje_sin_resultados(driver):
    return driver.find_element(
        By.XPATH, "//p[contains(text(),'No hay productos para mostrar')]"
    )


def test_hu04_cp01_camino_feliz_lista_todos(driver):
    preparar_inventario(driver)
    nombres = esperar_que(driver, lambda n: "Base liquida" in n)
    assert "Labial mate rojo" in nombres
    assert "Base liquida" in nombres


def test_hu04_cp01_camino_feliz_buscar_nombre_y_categoria(driver):
    preparar_inventario(driver)
    buscar(driver, "labial")
    nombres = esperar_que(driver, lambda n: "Base liquida" not in n)
    assert "Labial mate rojo" in nombres
    assert "Base liquida" not in nombres
    buscar(driver, "rostro")
    nombres = esperar_que(driver, lambda n: "Labial mate rojo" not in n)
    assert "Base liquida" in nombres
    assert "Labial mate rojo" not in nombres


def test_hu04_cp02_negativa_sin_coincidencias(driver):
    preparar_inventario(driver)
    buscar(driver, "zzzxyz")
    nombres = esperar_que(driver, lambda n: n == [])
    assert nombres == []
    assert mensaje_sin_resultados(driver).is_displayed()


def test_hu04_cp03_limites_texto_vacio_muestra_todos(driver):
    preparar_inventario(driver)
    buscar(driver, "labial")
    nombres = esperar_que(driver, lambda n: "Base liquida" not in n)
    assert "Base liquida" not in nombres
    buscar(driver, "")
    nombres = esperar_que(driver, lambda n: "Base liquida" in n)
    assert "Labial mate rojo" in nombres
    assert "Base liquida" in nombres


def test_hu04_cp03_limites_mayusculas_y_espacios(driver):
    preparar_inventario(driver)
    buscar(driver, "  LABIAL  ")
    nombres = esperar_que(driver, lambda n: "Base liquida" not in n)
    assert "Labial mate rojo" in nombres
    assert "Base liquida" not in nombres


def test_hu04_cp03_limites_chip_y_texto_combinados(driver):
    preparar_inventario(driver)
    driver.find_element(
        By.XPATH, "//button[contains(@class,'chip') and normalize-space()='Labios']"
    ).click()
    nombres = esperar_que(driver, lambda n: "Base liquida" not in n)
    assert "Labial mate rojo" in nombres
    assert "Base liquida" not in nombres
    buscar(driver, "base")
    nombres = esperar_que(driver, lambda n: "Labial mate rojo" not in n)
    assert "Labial mate rojo" not in nombres
    assert "Base liquida" not in nombres
    assert mensaje_sin_resultados(driver).is_displayed()
