# 🚦 Inteligência de Dados: Análise de Acidentes Rodoviários (PRF 2025)

![Status do Projeto](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen)
![Ferramentas](https://img.shields.io/badge/Ferramentas-Python%20%7C%20Pandas%20%7C%20Looker%20Studio-blue)

## 📌 Sobre o Projeto
Este projeto foi desenvolvido como trabalho final do curso de Analista de Dados. O objetivo foi transformar dados brutos da Polícia Rodoviária Federal em um dashboard interativo capaz de gerar insights estratégicos sobre a segurança nas estradas brasileiras em 2025.

🔗 **[CLIQUE AQUI PARA ACESSAR O DASHBOARD INTERATIVO](https://datastudio.google.com/reporting/309c711b-ca03-4eb2-abea-6a8a43a1a171)**

---

## 🛠️ Etapas do Desenvolvimento

### 1. Tratamento de Dados (Python)
Utilizei a biblioteca **Pandas** para realizar a limpeza e engenharia de dados em um dataset de 300 mil linhas:
* **Limpeza:** Tratamento de valores ausentes em idade e sexo, remoção de outliers.
* **Feature Engineering:** * Criada a coluna `is_fds` para identificar acidentes em finais de semana.
  * Criada a coluna `nivel_severidade` (Score de 1 a 3) para medir a letalidade.
* **Padronização:** Conversão de formatos de data (ISO 8601) e strings.

### 2. Visualização e BI (Looker Studio)
Desenvolvimento de um dashboard de alta densidade em **Dark Mode**, focado em apresentar as métricas principais de forma imediata e centralizada.

---

## 🖥️ Preview do Dashboard

<img width="1300" height="704" alt="Captura de tela 2026-05-13 230548" src="https://github.com/user-attachments/assets/0e30e8f9-59eb-4329-94d5-db1a69e3c07d" />



---

## 📊 Insights Extraídos
* **Volume Crítico:** Foram mapeadas **300 mil ocorrências**.
* **Índice de Severidade:** A média de **2,06** revela que a maioria dos acidentes envolve vítimas.
* **Janela de Risco:** 55% das ocorrências concentram-se em **Pleno Dia**.
* **Fator Clima:** Céu nublado e chuva somam quase **80 mil registros**, um insight crucial para campanhas de segurança.

---
### 📂 Fonte dos Dados
Os dados brutos utilizados nesta análise foram extraídos do portal de **Dados Abertos da Polícia Rodoviária Federal (PRF)**. 
* **Link oficial:** [Dados Abertos - PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf)
* **Período analisado:** Janeiro a Dezembro de 2025.


---
## 📩 Contato
Vamos trocar uma ideia sobre dados?

* **LinkedIn:** [Gabriel Araujo](https://www.linkedin.com/in/gabriel-araujo-a99a833a4/)
* **E-mail:** [gabrielaraujobr99@gmail.com](mailto:gabrielaraujobr99@gmail.com)
* **Formação:** Estudante de Engenharia Agronômica - UnB (Universidade de Brasília)
