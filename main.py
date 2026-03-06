import subprocess
import requests
from bs4 import BeautifulSoup

# 1. Classe de Dados (Modelo)
class Episodio:
    def __init__(self, titulo, url_video):
        self.titulo = titulo
        self.url_video = url_video

# 2. Classe que lida com o Vídeo (Player)
class ReprodutorMPV:
    def __init__(self):
        # Aqui definimos o comando do sistema para chamar o player
        self.player_path = "./mpv.exe"

    def reproduzir(self, episodio):
        print(f"\n[Player] Iniciando o MPV para: {episodio.titulo}...")
        
        # O subprocess roda um comando no seu terminal, como se você digitasse: mpv "link"
        try:
            subprocess.run([self.player_path, episodio.url_video])
        except FileNotFoundError:
            print("Erro: O MPV não está instalado ou não foi encontrado no seu sistema.")

# 3. Classe que bussca os dados na Web (Scrapper)
class BuscadorAnime:
    def __init__(self):
        # O User-Agent "engana" o site, fazendo-o pensar que somos um navegador Chrome real. e não um robô Python.
        self.headers = {
            "User-Agent": "Mozilla5.0 (Windowns NT 10.0; Win64; x64) AplleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    def buscar_episodio_teste(self):
        print("\n[Buscador] Acessando a internet para extrair dados...")

        # URL de teste (uma página aleatória da Wikipedia sobre animes)
        url = "https://pt.wikipedia.org/wiki/Anime"

        # 1. Fazendo a requisição (baixando a página)
        resposta = requests.get(url, headers=self.headers)

        # 2. Passando o HTML para o BeautifulSoup analisar
        site = BeautifulSoup(resposta.text, "html.parser")

        # 3. Extraindo o título principal da página (a tag <h1> do HTML)
        titulo_extraido = site.find("h1").text
        print(f"[Buscador] Extração bem-sucedida! Título encontrado: {titulo_extraido}")

        # Retornamos um objeto Episodio montado com o dado real que extraímos
        return Episodio(titulo_extraido, "https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4")

# 4. Classe Principal que controla o fluxo (Controller)
class AppAnime:
    def __init__(self):
        # Instanciamos o player assim que o App é criado
        self.player = ReprodutorMPV()
        self.buscador = BuscadorAnime() # Instanciamos o novo buscador

    def iniciar(self):
        print("=== Bem-vindo ao Terminal Anime Player ===")
        
        # O App pede pro Buscador pesquisar, e depois entrega o resultado pro Player tocar.
        episodio_encontrado = self.buscador.buscar_episodio_teste()

        # Chamando o player para rodar o objeto episódio
        self.player.reproduzir(episodio_encontrado)

# Ponto de entrada do script Python
if __name__ == "__main__":
    app = AppAnime()
    app.iniciar()