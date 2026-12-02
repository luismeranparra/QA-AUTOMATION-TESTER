import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

URL = "https://www.saucedemo.com"


@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def login(driver, usuario, clave):
    driver.get(URL)
    driver.find_element(By.ID, "user-name").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(clave)
    driver.find_element(By.ID, "login-button").click()


def test_login_exitoso(driver):
    login(driver, "standard_user", "secret_sauce")
    assert driver.current_url == URL + "/inventory.html"


def test_login_clave_incorrecta(driver):
    login(driver, "standard_user", "clave_mala")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "do not match" in error.text


def test_usuario_bloqueado(driver):
    login(driver, "locked_out_user", "secret_sauce")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "locked out" in error.text


def test_campos_vacios(driver):
    login(driver, "", "")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "Username is required" in error.text


def test_agregar_y_quitar_del_carrito(driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    badge = wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "shopping_cart_badge")))
    assert badge.text == "1"

    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    wait.until(EC.invisibility_of_element_located(
        (By.CLASS_NAME, "shopping_cart_badge")))
    assert len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 0
  
---  "Estamos Probando" 