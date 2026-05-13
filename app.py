#bibliotecas para webscraping
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

# Serviços dos google 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

#biblioteca para manipulação de dados
import pandas as pd

#biblioteca para manipulação de tempo
import time


#Configuração do drive e configuração da janela do navegador.
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

#Deixar em tela cheia o navegador.
driver.maximize_window()

#Entrando no site RPA Challenge
driver.get("https://www.rpachallenge.com/")

#Lendo a tabela do excel usando o pandas e retirando os espaços dos cabeçalhos (strip)
tabela = pd.read_excel("Challenge.xlsx")
tabela.columns = tabela.columns.str.strip()

#Clicando no botão "Start" para iniciar o desafio
driver.find_element(By.XPATH, "//button[text()='Start']").click()

# O LOOP: Para cada linha da nossa tabela...
for indice, linha in tabela.iterrows():

    # Extrair os dados da linha atual e salvar em variáveis
    # O nome dentro dos colchetes deve ser IGUAL ao cabeçalho da planilha
    nome_do_usuario = linha["First Name"]
    ultimo_nome = linha["Last Name"]
    nome_da_empresa = linha["Company Name"]
    cargo_da_usuario = linha["Role in Company"]
    endereco = linha["Address"]
    email = linha["Email"]
    numero_de_telefone = linha["Phone Number"]

    #Localiza os campos no site e preencher com os dados extraídos da tabela
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelFirstName']").send_keys(nome_do_usuario)
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelLastName']").send_keys(ultimo_nome)
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelEmail']").send_keys(email)
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelRole']").send_keys(cargo_da_usuario)
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelCompanyName']").send_keys(nome_da_empresa)
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelAddress']").send_keys(endereco)
    driver.find_element(By.CSS_SELECTOR, "input[ng-reflect-name='labelPhone']").send_keys(str(numero_de_telefone))

    #Localiza o botão "Submit" e clica para enviar o formulário
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

    #Aguardar 2 segundos para garantir que o formulário seja processado antes de passar para a próxima linha
    time.sleep(2)

# Após preencher e enviar todos os formulários, aguardar 7 segundos para visualizar o resultado final antes de fechar o navegador
time.sleep(7)
driver.quit()