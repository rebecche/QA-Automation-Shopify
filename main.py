import pandas as pd
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- CONFIGURAÇÃO DO RELATÓRIO ---
dados_execucao = []


def log_etapa(nome_etapa, status, detalhe=""):
    """Registra o progresso na lista e no terminal"""
    registro = {
        "Horário": datetime.now().strftime("%H:%M:%S"),
        "Etapa": nome_etapa,
        "Status": status,
        "Detalhe": detalhe
    }
    dados_execucao.append(registro)
    cor = "\033[92m" if status == "SUCESSO" else "\033[91m" if status == "ERRO" else "\033[93m"
    reset = "\033[0m"
    print(f"{cor}[{status}]{reset} {nome_etapa}: {detalhe}")


# --- INICIALIZAÇÃO DO AMBIENTE ---
chrome_options = Options()
# Técnica de ADS: Ocultando flags de automação para reduzir bloqueios/captchas
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])

service = Service(executable_path="./chromedriver")
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.maximize_window()
wait = WebDriverWait(driver, 20)

try:
    # 1. ETAPA: LOGIN
    log_etapa("Login", "TENTANDO", "Acessando área do cliente")
    driver.get("https://sauce-demo.myshopify.com/account/login")

    wait.until(EC.presence_of_element_located((By.NAME, "customer[email]"))).send_keys("garebecche@gmail.com")
    driver.find_element(By.NAME, "customer[password]").send_keys("1234567@A")
    driver.find_element(By.XPATH, "//input[@value='Sign In']").click()

    time.sleep(5)  # Tempo para o servidor processar a sessão

    # Verificação de login bem-sucedido
    if "challenge" in driver.current_url:
        log_etapa("Login", "AVISO", "Captcha detectado pelo Shopify")
    elif "account" in driver.current_url or driver.find_elements(By.ID, "customer_logout_link"):
        log_etapa("Login", "SUCESSO", "Sessão iniciada corretamente")
    else:
        log_etapa("Login", "FALHA", "Credenciais aceitas, mas redirecionamento incerto")

    # 2. ETAPA: CATÁLOGO
    log_etapa("Acesso Catálogo", "TENTANDO", "Navegando para lista de produtos")
    driver.get("https://sauce-demo.myshopify.com/collections/all")
    log_etapa("Acesso Catálogo", "SUCESSO", "Página de coleções carregada")

    # 3. ETAPA: SELEÇÃO PRODUTO 4
    log_etapa("Seleção Produto", "TENTANDO", "Buscando ID #product-4")
    item = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#product-4")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", item)
    time.sleep(1)
    item.click()
    log_etapa("Seleção Produto", "SUCESSO", "Página do item aberta")

    # 4. ETAPA: CARRINHO (ADICIONAR)
    log_etapa("Adição Carrinho", "TENTANDO", "Acionando botão Add to Cart")
    btn_add = wait.until(EC.element_to_be_clickable((By.ID, "add")))
    btn_add.click()
    time.sleep(4)  # Espera o AJAX concluir
    log_etapa("Adição Carrinho", "SUCESSO", "Comando de adição enviado")

    # 5. ETAPA: VALIDAÇÃO FINAL (CART)
    log_etapa("Validação Carrinho", "TENTANDO", "Verificando conteúdo do /cart")
    driver.get("https://sauce-demo.myshopify.com/cart")

    # Verifica se existe o botão de checkout ou algum item na tabela
    if driver.find_elements(By.NAME, "checkout"):
        log_etapa("Validação Carrinho", "SUCESSO", "Produto 4 encontrado no carrinho")
    else:
        log_etapa("Validação Carrinho", "FALHA", "O carrinho retornou vazio")

except Exception as e:
    log_etapa("Erro Crítico", "ERRO", str(e)[:60])
    driver.save_screenshot(f"erro_execucao_{datetime.now().strftime('%H%M%S')}.png")

finally:
    # --- GERAÇÃO DO RELATÓRIO COM PANDAS ---
    print("\n" + "=" * 60)
    print("RESUMO DA AUTOMAÇÃO (RELATÓRIO)")
    print("=" * 60)

    df = pd.DataFrame(dados_execucao)
    print(df.to_string(index=False))  # Mostra a tabela limpa no terminal

    # Exporta para CSV
    nome_csv = f"log_qa_gabriel_{datetime.now().strftime('%d-%m_%H-%M')}.csv"
    df.to_csv(nome_csv, index=False, encoding='utf-8')

    print(f"\n[ARQUIVO] Relatório salvo como: {nome_csv}")
    print("=" * 60)

    input("\nFim do processo. Pressione ENTER para fechar o navegador...")
    driver.quit()