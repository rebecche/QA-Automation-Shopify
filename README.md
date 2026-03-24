*Read this in [Português](#-framework-de-automação-de-qa---e-commerce)*

# 🛒 QA Automation Framework - E-commerce

This project is an automated testing ecosystem developed using **Python** and **Selenium**. The primary objective is to demonstrate the application of software engineering best practices within **Quality Assurance (QA)** processes.

## Technical Context & Decision Making

Initially, I started testing within **Salesforce** and **Google Maps** environments. However, I identified that these platforms utilize complex dynamic rendering technologies (such as Shadow DOM and Canvas), which hinder the maintenance of stable selectors within an agile study scope.

To demonstrate fluency in **Selenium WebDriver** and **Page Object** concepts, I chose to build this robust framework in an e-commerce environment (**Sauce Demo**). The focus shifted from simple interaction to creating a resilient system featuring:
* **Exception Handling:** Runtime error recovery.
* **Log Capture (Audit Trail):** Full traceability for every execution step.
* **Data Persistence:** Exporting results to CSV via Pandas for management analysis.

## Features

* **Persistent Login:** Authentication simulating human behavior to prevent automated blocks.
* **End-to-End Flow:** Navigation through sidebar, catalog, adding to cart, and checkout.
* **Dynamic Reporting:** Automatic log generation with timestamps, status, and technical observations.
* **Visual Evidence:** Automatic screenshot capture in case of critical failures.

## Technologies & Dependencies

* **Language:** Python 3.14+
* **Framework:** Selenium WebDriver
* **Data Analysis:** Pandas
* **Drivers:** `chromedriver` (Included in the root directory).
  * **Compatibility Note:** The included driver was compiled specifically for **macOS (Apple Silicon - ARM64 architecture)**, as the project was developed on a **MacBook Air M4**.
  * *To run on Windows or Intel-based Macs, the binary must be replaced with the driver corresponding to your browser version.*

## Development Methodology

This project was developed using an **AI-Assisted Development** approach. I utilized Artificial Intelligence tools for:
* **Logic Refinement:** Optimization of `try/except` blocks and session state management.
* **Code Review:** Validation of best practices and optimization of CSS/XPath selectors.
* **Documentation:** Assistance in structuring this README and audit logs.

This choice allowed me to learn significantly faster than by only reading static documentation. It also enabled me to focus on **system architecture** and **business problem solving** (such as session persistence), ensuring a more agile and robust delivery.

## Getting Started

1. **Setup:** Run the configuration script to ensure all necessary libraries are installed:
   ```bash
   python setup_env.py
   
---

# 🛒 Framework de Automação de QA - E-commerce

Este projeto consiste em um ecossistema de testes automatizados desenvolvido em **Python** e **Selenium**. O objetivo principal é demonstrar a aplicação de boas práticas de engenharia de software em processos de **Quality Assurance (QA)**.

## Contexto Técnico e Tomada de Decisão

Iniciei os testes originalmente em ambientes **Salesforce** e depois **Google Maps**. Contudo, identifiquei que essas plataformas utilizam tecnologias de renderização dinâmica complexas (como Shadow DOM e Canvas), que dificultam a manutenção de seletores estáveis em um escopo de estudo ágil. 

Para demonstrar fluência em **Selenium WebDriver** e conceitos de **Page Objects**, optei por construir este framework robusto em um ambiente de e-commerce (**Sauce Demo**). O foco foi deslocado da simples interação para a criação de um sistema resiliente, com:
* **Tratamento de Exceções:** Recuperação de erros em tempo de execução.
* **Captura de Logs (Audit Trail):** Rastreabilidade completa de cada etapa.
* **Persistência de Dados:** Exportação de resultados para CSV via Pandas para análise gerencial.

## Funcionalidades

* **Login Persistente:** Autenticação simulando comportamento humano para evitar bloqueios.
* **Fluxo End-to-End:** Navegação via sidebar, catálogo, adição ao carrinho e checkout.
* **Relatório Dinâmico:** Geração automática de log com timestamp, status e observações técnicas.
* **Evidência Visual:** Captura de screenshots automática em caso de falhas críticas.

## Tecnologias e Dependências

* **Linguagem:** Python 3.14+
* **Framework:** Selenium WebDriver
* **Análise de Dados:** Pandas
* **Drivers:**  `chromedriver` (Incluso na raiz). 
  * **Nota de Compatibilidade:** O driver incluso foi compilado especificamente para **macOS (Apple Silicon - Arquitetura ARM64)**, pois o projeto foi desenvolvido em um **MacBook Air M4**. 
  * *Para execução em Windows ou Macs Intel, é necessário substituir o binário pelo respectivo driver da versão do seu navegador.*

## Metodologia de Desenvolvimento

O projeto foi desenvolvido utilizando uma abordagem de **AI-Assisted Development**. Utilizei ferramentas de Inteligência Artificial para:
* **Refinamento Lógico:** Otimização de blocos `try/except` e gestão de estados de sessão.
* **Code Review:** Validação de boas práticas e otimização de seletores CSS/XPath.
* **Documentação:** Auxílio na estruturação deste README e dos logs de auditoria.

Essa escolha me permitiu aprender muito mais rápido do que se estivesse apenas lendo documentações estáticas. E também me permitiu focar na arquitetura do sistema e na **resolução de problemas de negócio** (como a persistência da sessão), garantindo uma entrega mais ágil e robusta.


## Como Executar

1. **Preparação:** Execute o script de configuração para garantir as bibliotecas necessárias:
   ```bash
   python setup_env.py
   
## ⚖️ Licença

Este projeto está sob a licença **MIT**.
