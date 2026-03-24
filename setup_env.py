import subprocess
import sys


def instalar_dependencias():
    # Lista de bibliotecas que o meu projeto de QA usa
    libraries = ["selenium", "pandas"]

    print("=== Verificador de Ambiente QA Gabriel ===")

    for lib in libraries:
        try:
            # Tenta importar a biblioteca para ver se já existe
            __import__(lib)
            print(f"[OK] {lib} já está instalada.")
        except ImportError:
            # Se não existir, instala via pip
            print(f"[!] {lib} não encontrada. Instalando...")
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", lib])
                print(f"[SUCESSO] {lib} instalada com sucesso.")
            except Exception as e:
                print(f"[ERRO] Falha ao instalar {lib}: {e}")

    print("\nAmbiente pronto para rodar o bot de QA!")
    print("Lembre-se de ter o 'chromedriver' na pasta do projeto.")
    print("Este projeto foi desenvolvido em um Macbook Air M4, portanto, para execução em Windows ou Macs Intel, é necessário substituir o binário pelo respectivo driver da versão do seu navegador.")


if __name__ == "__main__":
    instalar_dependencias()