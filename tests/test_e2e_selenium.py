import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.skipif(os.getenv("SKIP_E2E") == "1", reason="E2E desabilitado por variável de ambiente")
def test_fluxo_compra_e2e():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("http://localhost:5000")

        wait = WebDriverWait(driver, 10)
        produto_input = wait.until(EC.presence_of_element_located((By.ID, "produto_id")))
        quantidade_input = driver.find_element(By.ID, "quantidade")
        botao = driver.find_element(By.ID, "comprar")

        produto_input.clear()
        produto_input.send_keys("1")
        quantidade_input.clear()
        quantidade_input.send_keys("1")
        botao.click()

        wait.until(
        EC.text_to_be_present_in_element(
        (By.ID, "mensagem"),
        "Compra realizada com sucesso"
        )
            )

        mensagem = driver.find_element(By.ID, "mensagem")
        assert "Compra realizada com sucesso" in mensagem.text
    finally:
        driver.quit()
