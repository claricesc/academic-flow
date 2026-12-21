
from playwright.sync_api import sync_playwright
from automation.disciplines import extract_disciplines


def open_eniac(headless=False):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()

#        page.goto(
#            "https://eniac-edu.grupoa.education/plataforma/",
#            wait_until="domcontentloaded"
#        )
        
        page.goto(
            "https://eniac-edu.grupoa.education/plataforma/",
            wait_until="commit",
            timeout=60000
            )
        
        page.locator("body").wait_for(
            state="visible",
            timeout=30000
            )

        print("\nFaça login manualmente no ENIAC.")
        print("Entre na disciplina que deseja analisar.")

        input(
            "\nQuando estiver dentro da disciplina, "
            "pressione ENTER aqui..."
        )

        try:
            # Extrair informações da disciplina
            dados = extract_disciplines(page)

            # Capturar o HTML da página
            html = page.content()

            print("\n========== HTML DA PÁGINA ==========")
            print(html[:10000])
            print("\n====================================")

            # Exibir informações encontradas
            print("\n========== ACADEMIC FLOW ==========")
            print("Título:", dados["titulo"])
            print("URL:", dados["url"])
            print("\nCONTEÚDO ENCONTRADO:")
            print(dados["text"][:5000])
            print("\n===================================")

        except Exception as erro:
            print("Erro ao analisar a página:", erro)

        input("\nPressione ENTER para fechar o navegador...")

        browser.close()
