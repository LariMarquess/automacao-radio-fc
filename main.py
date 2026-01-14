import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.firefox import GeckoDriverManager

def teste_agora():
    print("--- INICIANDO SISTEMA AUTOMAÇÃO DE LOGIN ---")
    options = Options()
    options.set_preference("detach", True)

    try:
        print("Abrindo Firefox...")
        service = Service(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        driver.maximize_window()

        print("Acessando o portal...")
        driver.get("https://portal.projetomusique.com/login")
        time.sleep(4)

        user_field = driver.find_element(By.XPATH, "//input[contains(@type, 'text') or contains(@name, 'login')]")
        pass_field = driver.find_element(By.XPATH, "//input[@type='password']")

        # Substitua pelas suas credenciais reais apenas no seu PC
        user_field.send_keys("SEU_USUARIO_AQUI")
        pass_field.send_keys("SUA_SENHA_AQUI")

        pass_field.submit()
        print("✅ LOGIN EXECUTADO!")

    except Exception as e:
        print(f"\n❌ OCORREU UM ERRO: {e}")

    print("\nDESENVOLVIDO POR LARISSA MARQUES")

if __name__ == "__main__":
    teste_agora()