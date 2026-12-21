
import re


def extract_disciplines(page):
    """
    Captura e organiza informações da página atual do ENIAC.
    Não responde nem envia atividades.
    """

    page.wait_for_load_state("domcontentloaded")

    # Capturar informações básicas
    titulo = page.title()
    url = page.url
    texto = page.locator("body").inner_text(timeout=15000)

    # Organizar o texto em linhas
    linhas = [
        linha.strip()
        for linha in texto.splitlines()
        if linha.strip()
    ]

    # Identificar percentual de conclusão
    progresso = re.search(r"(\d{1,3})\s*%", texto)

    percentual = (
        int(progresso.group(1))
        if progresso
        else None
    )

    # Seções que queremos identificar
    secoes_conhecidas = [
        "COMECE POR AQUI",
        "MATERIAIS DE ESTUDOS",
        "TESTE DE DESEMPENHO",
        "PROVA",
        "APRENDA +"
    ]

    # Status reconhecidos pela plataforma
    status_conhecidos = [
        "EM ANDAMENTO",
        "CONCLUÍDO",
        "CONCLUÍDA",
        "NÃO INICIADO",
        "NÃO INICIADA"
    ]

    secoes = []

    for indice, linha in enumerate(linhas):

        nome = linha.upper()

        if nome in secoes_conhecidas:

            status = "Não identificado"

            # Verificar se a próxima linha informa o status
            if indice + 1 < len(linhas):

                proxima_linha = linhas[indice + 1].upper()

                if proxima_linha in status_conhecidos:
                    status = linhas[indice + 1]

            secoes.append({
                "nome": linha,
                "status": status
            })

    # Organizar os dados
    dados = {
        "titulo": titulo,
        "url": url,
        "progresso": percentual,
        "secoes": secoes,
        "text": texto
    }

    return dados
