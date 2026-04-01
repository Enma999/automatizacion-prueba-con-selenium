import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os

# ==========================================
# CONFIGURACIÓN
# ==========================================
@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10) # Espera inteligente
    yield driver
    driver.quit()

def tomar_captura(driver, nombre):
    if not os.path.exists("capturas"):
        os.makedirs("capturas")
    driver.save_screenshot(f"capturas/{nombre}.png")

# ==========================================
# PRUEBA 1: CAMINO FELIZ (Buscar ITLA y entrar)
# ==========================================
def test_1_feliz(driver):
    driver.get("https://www.google.com")
    
    # Escribimos y enviamos ENTER directamente (Evita el error del botón)
    caja = driver.find_element(By.NAME, "q")
    caja.send_keys("Instituto Tecnologico de las Americas ITLA" + Keys.ENTER)
    time.sleep(2)
    
    # TRUCO INFALIBLE: Extraemos el enlace del primer resultado y navegamos a él directamente
    enlace = driver.find_element(By.XPATH, "(//a[.//h3])[1]").get_attribute("href")
    driver.get(enlace) 
    
    time.sleep(2)
    tomar_captura(driver, "1_feliz")
    assert "itla" in driver.current_url.lower()

# ==========================================
# PRUEBA 2: NEGATIVA (Buscar invento sin resultados)
# ==========================================
def test_2_negativa(driver):
    driver.get("https://www.google.com")
    
    caja = driver.find_element(By.NAME, "q")
    caja.send_keys("Github" + Keys.ENTER)
    time.sleep(2)
    
    tomar_captura(driver, "2_negativa")
    
    # Validamos que al buscar algo falso, Google no devuelva enlaces con títulos (h3)
    resultados = driver.find_elements(By.XPATH, "//a[.//h3]")
    assert len(resultados) == 0

# ==========================================
# PRUEBA 3: LÍMITES (Exceso de palabras permitidas)
# ==========================================
def test_3_limites(driver):
    driver.get("https://www.google.com")
    
    caja = driver.find_element(By.NAME, "q")
    # Límite: Repetimos una palabra muchas veces para saturar el buscador
    caja.send_keys("Python tutorial " * 15 + Keys.ENTER)
    time.sleep(2)
    
    # Extraemos el primer resultado y entramos
    enlace = driver.find_element(By.XPATH, "(//a[.//h3])[1]").get_attribute("href")
    driver.get(enlace)
    
    time.sleep(2)
    tomar_captura(driver, "3_limites")
    assert "python" in driver.page_source.lower()

# ==========================================
# PRUEBA 4: CAMINO FELIZ B (Buscar otra web y entrar)
# ==========================================
def test_4_python(driver):
    driver.get("https://www.google.com")
    
    caja = driver.find_element(By.NAME, "q")
    caja.send_keys("Python org" + Keys.ENTER)
    time.sleep(2)
    
    enlace = driver.find_element(By.XPATH, "(//a[.//h3])[1]").get_attribute("href")
    driver.get(enlace)
    
    time.sleep(2)
    tomar_captura(driver, "4_python")
    assert "python" in driver.current_url.lower()

# ==========================================
# PRUEBA 5: BÚSQUEDA EN BLANCO
# ==========================================
def test_5_blanco(driver):
    driver.get("https://www.google.com")
    
    caja = driver.find_element(By.NAME, "q")
    caja.send_keys(Keys.ENTER) # Enviar vacío
    time.sleep(2)
    
    tomar_captura(driver, "5_blanco")
    # Como buscó en blanco, debe quedarse en la página de Google
    assert "Google" in driver.title