from playwright.sync_api import sync_playwright
import time

# Apenas ambiente local de laboratório
URL = "http://127.0.0.1:5000"

TOTAL_VISUALIZACOES = 20
INTERVALO = 1


def gerar_visualizacoes():

    # Segurança didática: impede uso acidental em domínio público
    if not (
        URL.startswith("http://127.0.0.1")
        or URL.startswith("http://localhost")
    ):
        raise RuntimeError(
            "Este laboratório só permite localhost."
        )

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=True
        )

        for numero in range(
            1,
            TOTAL_VISUALIZACOES + 1
        ):

            # Novo contexto = navegador isolado para este teste
            context = browser.new_context()

            page = context.new_page()

            try:
                resposta = page.goto(
                    URL,
                    wait_until="load",
                    timeout=15000
                )

                # Aguarda JavaScript da página executar
                page.wait_for_timeout(500)

                status = (
                    resposta.status
                    if resposta
                    else "?"
                )

                print(
                    f"[{numero:03}/"
                    f"{TOTAL_VISUALIZACOES:03}] "
                    f"HTTP {status} | "
                    f"visualização simulada"
                )

            except Exception as erro:

                print(
                    f"[{numero:03}] "
                    f"ERRO: {erro}"
                )

            finally:

                context.close()

            time.sleep(INTERVALO)

        browser.close()


if __name__ == "__main__":
    gerar_visualizacoes()