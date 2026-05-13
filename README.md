# RPA Challenge | Python + Selenium

Este repositório apresenta uma solução automatizada para o [RPA Challenge](https://www.rpachallenge.com/). O projeto consiste em um robô que lê dados de uma planilha local e preenche um formulário web repetidas vezes, no menor tempo possível e com 100% de precisão.

## O Desafio

A arquitetura do site alvo altera a posição e os IDs dos campos do formulário a cada nova submissão. Para contornar essa variação dinâmica estrutural e evitar a quebra da automação, a estratégia adotada foi mapear os elementos web utilizando o atributo constante `ng-reflect-name` através de seletores CSS.

## Stack Tecnológico

* **Python 3**
* **Selenium:** Automação e interação direta com o DOM.
* **Pandas:** Extração e tratamento de dados em lote do arquivo Excel.
* **Webdriver Manager:** Gerenciamento automático de versão do binário do Chrome.

## Como executar localmente

Para testar o projeto, é necessário ter o Python e o Google Chrome instalados em sua máquina.

1. Baixe os arquivos do repositório (garanta que o arquivo principal e a planilha `Challenge.xlsx` estejam no mesmo diretório).
2. Abra o terminal na pasta do projeto e instale as dependências:

```bash
pip install selenium pandas webdriver-manager openpyxl
