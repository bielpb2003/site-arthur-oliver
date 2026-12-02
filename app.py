from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="pt-br">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>Arthur Oliver | Curso de Barbearia</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                background: #101010;
                color: white;
                font-family: Arial, sans-serif;
            }

            header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 25px 8%;
                border-bottom: 1px solid #292929;
            }

            .logo {
                display: flex;
                align-items: center;
                gap: 12px;
                font-size: 25px;
                font-weight: bold;
                letter-spacing: 2px;
                color: #0000ff;
            }

            .logo img {
                width: 55px;
                height: 55px;
                object-fit: cover;
                border-radius: 50%;
                border: 2px solid #0000ff;
            }

            nav {
                display: flex;
                align-items: center;
                gap: 30px;
            }

            nav a {
                color: white;
                text-decoration: none;
                font-size: 14px;
            }

            .botao {
                border: 1px solid #0000ff;
                padding: 13px 22px;
                border-radius: 30px;
                color: #0000ff;
            }

            main {
                text-align: center;
                padding: 100px 20px;
            }

            h1 {
                font-size: 48px;
                margin-bottom: 20px;
            }

            h1 span {
                color: #0000ff;
            }

            .descricao {
                color: #aaa;
                font-size: 17px;
                line-height: 1.6;
                margin-bottom: 40px;
            }

            .video {
                max-width: 750px;
                margin: auto;
                padding: 100px 20px;
                background: #202020;
                border: 1px solid #444;
                border-radius: 15px;
                color: #0000ff;
            }

            .comprar {
                display: inline-block;
                margin-top: 35px;
                padding: 17px 35px;
                background: #0000ff;
                color: white;
                text-decoration: none;
                border-radius: 30px;
                font-weight: bold;
            }

            .comprar:hover {
                background: #0000cc;
            }

            /* CARROSSEL */

            .carrossel {
                display: flex;
                align-items: center;
                gap: 15px;
                max-width: 900px;
                margin: 50px auto;
            }

            .galeria {
                display: flex;
                gap: 15px;
                overflow-x: auto;
                scroll-behavior: smooth;
                scrollbar-width: none;
                flex: 1;
            }

            .galeria::-webkit-scrollbar {
                display: none;
            }

            .galeria img {
                min-width: 220px;
                width: 220px;
                height: 260px;
                object-fit: cover;
                border-radius: 12px;
                border: 1px solid #333;
            }

            .carrossel button {
                background: #0000ff;
                color: white;
                border: none;
                border-radius: 50%;
                width: 40px;
                height: 40px;
                cursor: pointer;
                flex-shrink: 0;
            }

            @media (max-width: 650px) {
                header {
                    flex-direction: column;
                    gap: 20px;
                }

                nav {
                    flex-wrap: wrap;
                    justify-content: center;
                    gap: 15px;
                }

                h1 {
                    font-size: 34px;
                }

                main {
                    padding-top: 65px;
                }
            }
        </style>
    </head>

    <body>

        <header>

            <div class="logo">
                <img src="/static/arthur.jpeg" alt="Arthur Oliver">
                <span>ARTHUR OLIVER</span>
            </div>

            <nav>
                <a href="#sobre">Sobre</a>
                <a href="#curso">O Curso</a>
                <a href="#duvidas">Dúvidas</a>
                <a href="#curso" class="botao">Garantir meu acesso ↗️</a>
            </nav>

        </header>

        <main id="sobre">

            <h1>
                Domine o corte 100% na <span>tesoura.</span>
            </h1>

            <p class="descricao">
                Aprenda técnicas profissionais de barbearia
                e desenvolva suas habilidades com Arthur Oliver.
            </p>

            <div class="video" id="curso">
                <h2>ARTHUR OLIVER</h2>
                <p>Apresentação do curso em breve</p>
            </div>

            <a href="https://vt.tiktok.com/ZSsxWFXYv/"
               class="comprar"
               target="_blank"
               rel="noopener noreferrer">
                QUERO CONHECER O CURSO
            </a>

            <div class="carrossel">

                <button onclick="mover(-1)">❮</button>

                <div class="galeria" id="galeria">
                    <img src="/static/arthur2.jpeg" alt="Arthur 2">
                    <img src="/static/arthur3.jpeg" alt="Arthur 3">
                    <img src="/static/arthur1.jpeg" alt="Arthur 1">
                </div>

                <button onclick="mover(1)">❯</button>

            </div>

        </main>

        <script>
            function mover(direcao) {
                const galeria = document.getElementById("galeria");

                galeria.scrollBy({
                    left: direcao * 250,
                    behavior: "smooth"
                });
            }
        </script>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)