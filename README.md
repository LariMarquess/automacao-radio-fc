# 📻 Automação de Login - Rádio Ferreira Costa (Projeto Musique)

Este projeto de **RPA (Robotic Process Automation)** foi desenvolvido para automatizar o acesso ao portal de gerenciamento da rádio interna da **Ferreira Costa**. O script realiza a abertura do navegador, preenchimento de credenciais e o login de forma segura e rápida.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.12 (ou superior)
* **IDE:** PyCharm
* **Automação:** Selenium WebDriver
* **Gerenciador de Driver:** Webdriver Manager

## 📦 Bibliotecas e Instalação

Para desenvolver esta automação, utilizei o terminal do **PyCharm** para instalar as seguintes dependências:

1.  **Selenium:** Responsável por controlar o navegador.
    ```bash
    pip install selenium
    ```

2.  **Webdriver Manager:** Garante que o driver do navegador (GeckoDriver) esteja sempre atualizado.
    ```bash
    pip install webdriver-manager
    ```

**Dica:** Você também pode instalar todas de uma vez usando:
```bash
pip install -r requirements.txt

## ⚙️ Processo de Criação do Executável (.exe)

Para tornar o script utilizável em computadores que não possuem Python instalado, utilizei a biblioteca **PyInstaller**.

### Como gerar o executável:

1. No terminal do PyCharm, instale o PyInstaller:
```bash
pip install pyinstaller

2. Execute o comando:
pyinstaller --onefile --noconsole main.py

## 📋 Como usar este repositório

1. **Baixe os arquivos** para o seu computador.
2. **Abra o arquivo `main.py`** e insira o usuário e a senha nos campos indicados (substitua os placeholders).
3. **Execute o script** via PyCharm ou gere o seu próprio `.exe` seguindo o passo a passo acima.