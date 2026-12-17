"""Regras e simulação do River Strike; não importa PySide6 nem outra GUI."""

import math  # Calcula a curva do rio e movimentos laterais.
import random  # Sorteia inimigos e postos.
from entidades import Jogador, Tiro, Inimigo, Posto  # Importa somente estruturas de dados.


class Jogo:  # Contém todo o estado e as regras independentes da interface.
    LARGURA = 640  # Largura lógica do cenário.
    ALTURA = 700  # Altura lógica do cenário.

    def __init__(self, semente=None):  # A semente opcional permite testes repetíveis.
        self.random = random.Random(semente)  # Usa gerador próprio para não afetar outros sorteios.
        self.ativo = False  # Indica se a partida está em andamento.
        self.reiniciar()  # Inicializa os elementos da partida.

    def reiniciar(self):  # Prepara uma nova partida.
        self.jogador = Jogador(x=self.LARGURA / 2, y=self.ALTURA - 115)  # Posiciona o avião.
        self.tiros = []  # Limpa os projéteis.
        self.inimigos = []  # Limpa os inimigos.
        self.postos = []  # Limpa os postos.
        self.pontos = 0  # Zera a pontuação.
        self.tempo = 0.0  # Zera o relógio da partida.
        self.tempo_tiro = 0.0  # Controla a cadência dos disparos.
        self.tempo_inimigo = 0.0  # Controla a geração de inimigos.
        self.tempo_posto = 0.0  # Controla a geração de postos.
        self.direcao_x = 0  # Nenhuma direção horizontal inicialmente.
        self.direcao_y = 0  # Nenhuma direção vertical inicialmente.
        self.disparando = False  # O jogador ainda não está atirando.
        self.ativo = True  # A partida começa.
        self.fim = False  # A partida ainda não terminou.

    @property
    def nivel(self):  # Calcula o nível a partir dos pontos.
        return self.pontos // 1000  # A dificuldade sobe a cada mil pontos.

    @property
    def velocidade_cenario(self):  # A velocidade aumenta conforme o nível.
        return 115.0 + self.nivel * 18.0  # Retorna pixels por segundo.

    @property
    def largura_rio(self):  # O rio fica progressivamente mais estreito.
        return max(245.0, 430.0 - self.nivel * 22.0)  # Nunca deixa o rio estreito demais.

    def centro_rio(self, y, tempo=None):  # Calcula o centro do rio em determinada altura.
        t = self.tempo if tempo is None else tempo  # Usa o relógio atual ou o informado.
        return self.LARGURA / 2 + math.sin((y * 0.008) + t * 0.65) * 95 + math.sin(y * 0.003 + t * 0.28) * 35  # Curva sinuosa.

    def limites_rio(self, y):  # Devolve as margens esquerda e direita.
        centro = self.centro_rio(y)  # Obtém o centro do rio.
        metade = self.largura_rio / 2  # Calcula metade da largura.
        return centro - metade, centro + metade  # Retorna as duas margens.

    def definir_direcao(self, dx, dy):  # Atualiza a direção persistente do avião.
        self.direcao_x = max(-1, min(1, int(dx)))  # Limita o movimento horizontal.
        self.direcao_y = max(-1, min(1, int(dy)))  # Limita o movimento vertical.

    def definir_disparo(self, pressionado):  # Liga ou desliga o disparo contínuo.
        self.disparando = bool(pressionado)  # Guarda o estado da barra de espaço.

    def disparar(self):  # Cria um tiro respeitando o limite de quatro por segundo.
        if self.tempo_tiro >= 0.25:  # Um intervalo de 0,25 s equivale a quatro tiros por segundo.
            self.tiros.append(Tiro(self.jogador.x, self.jogador.y - 18))  # Cria o projétil.
            self.tempo_tiro = 0.0  # Reinicia o intervalo de disparo.

    @staticmethod
    def _colide(ax, ay, aw, ah, bx, by, bw, bh):  # Testa colisão entre dois retângulos.
        return abs(ax - bx) * 2 < (aw + bw) and abs(ay - by) * 2 < (ah + bh)  # Colisão AABB centralizada.

    def _criar_inimigo(self):  # Sorteia um inimigo dentro do rio.
        tipo = self.random.choices(["navio", "helicoptero", "ponte"], weights=[5, 3, 1])[0]  # Escolhe o tipo.
        y = -45.0  # Faz o inimigo entrar pelo topo.
        centro = self.centro_rio(y)  # Calcula o centro do rio no topo.
        margem = self.largura_rio / 2  # Calcula a metade da largura do rio.
        x = self.random.uniform(centro - margem * 0.72, centro + margem * 0.72)  # Mantém o inimigo dentro do rio.
        if tipo == "navio":  # Configura o navio.
            item = Inimigo(tipo, x, y, 38, 34, self.velocidade_cenario, 30)  # Navio vale 30 pontos.
        elif tipo == "helicoptero":  # Configura o helicóptero.
            item = Inimigo(tipo, x, y, 34, 27, self.velocidade_cenario * 0.9, 60, self.random.choice([-1, 1]))  # Patrulha lateral e vale 60.
        else:  # Configura a ponte.
            item = Inimigo(tipo, centro, y, self.largura_rio * 0.82, 25, self.velocidade_cenario * 0.82, 500)  # A ponte atravessa o rio e vale 500.
        self.inimigos.append(item)  # Adiciona o inimigo ao cenário.

    def _criar_posto(self):  # Cria um posto de combustível dentro do rio.
        y = -35.0  # Faz o posto entrar pelo topo.
        centro = self.centro_rio(y)  # Obtém o centro do rio.
        x = self.random.uniform(centro - self.largura_rio * 0.28, centro + self.largura_rio * 0.28)  # Escolhe posição segura.
        self.postos.append(Posto(x, y))  # Adiciona o posto.

    def _perder_vida(self):  # Aplica uma penalidade e reposiciona o avião.
        if self.jogador.invulneravel > 0 or self.fim:  # Evita perder várias vidas no mesmo impacto.
            return  # Não aplica outra penalidade durante a proteção.
        self.jogador.vidas -= 1  # Remove uma vida.
        self.jogador.x = self.LARGURA / 2  # Reposiciona horizontalmente.
        self.jogador.y = self.ALTURA - 115  # Reposiciona verticalmente.
        self.jogador.invulneravel = 1.6  # Concede proteção temporária.
        if self.jogador.vidas <= 0:  # Verifica se acabaram as vidas.
            self.jogador.vidas = 0  # Evita vidas negativas.
            self.fim = True  # Marca o fim da partida.
            self.ativo = False  # Para a simulação.

    def atualizar(self, dt):  # Avança a simulação com passos de no máximo 1/60 segundo.
        if not self.ativo or self.fim:  # Não atualiza uma partida parada.
            return  # Sai sem alterar o estado.
        restante = max(0.0, float(dt))  # Evita tempos negativos.
        while restante > 0:  # Divide o tempo recebido em pequenos passos.
            passo = min(restante, 1 / 60)  # Limita cada passo a 1/60 segundo.
            self._passo(passo)  # Executa a física em um passo curto.
            restante -= passo  # Desconta o tempo processado.
            if self.fim:  # Interrompe caso o jogador perca a última vida.
                break  # Evita simular depois do fim.

    def _passo(self, dt):  # Executa um único passo de física.
        self.tempo += dt  # Avança o relógio.
        self.tempo_tiro += dt  # Avança o temporizador de tiro.
        self.tempo_inimigo += dt  # Avança o temporizador de inimigos.
        self.tempo_posto += dt  # Avança o temporizador de postos.
        self.jogador.invulneravel = max(0.0, self.jogador.invulneravel - dt)  # Reduz proteção.
        self.jogador.combustivel -= dt  # Consome combustível por segundo.
        if self.jogador.combustivel <= 0:  # Tanque vazio custa uma vida.
            self.jogador.combustivel = 20.0  # Reinicia o tanque após a penalidade.
            self._perder_vida()  # Aplica perda de vida.
            if self.fim:  # Não continua se a partida acabou.
                return  # Encerra o passo.
        velocidade_jogador = 245.0  # Define velocidade de deslocamento do avião.
        self.jogador.x += self.direcao_x * velocidade_jogador * dt  # Move horizontalmente.
        self.jogador.y += self.direcao_y * velocidade_jogador * dt  # Move verticalmente.
        self.jogador.x = max(15, min(self.LARGURA - 15, self.jogador.x))  # Mantém dentro da tela.
        self.jogador.y = max(55, min(self.ALTURA - 35, self.jogador.y))  # Mantém dentro da tela.
        esquerda, direita = self.limites_rio(self.jogador.y)  # Calcula margens na altura do avião.
        if self.jogador.invulneravel <= 0 and (self.jogador.x - 10 < esquerda or self.jogador.x + 10 > direita):  # Verifica colisão com margem.
            self._perder_vida()  # Colidir com a margem custa uma vida.
        if self.disparando:  # Verifica se a tecla de tiro está pressionada.
            self.disparar()  # Tenta disparar conforme a cadência permitida.
        if self.tempo_inimigo >= max(0.42, 1.15 - self.nivel * 0.08):  # Dificuldade gera mais inimigos.
            self._criar_inimigo()  # Cria novo inimigo.
            self.tempo_inimigo = 0.0  # Reinicia o intervalo.
        if self.tempo_posto >= 8.0:  # Cria postos periodicamente.
            self._criar_posto()  # Adiciona posto de combustível.
            self.tempo_posto = 0.0  # Reinicia o intervalo.
        for tiro in self.tiros:  # Atualiza cada projétil.
            tiro.y -= tiro.velocidade * dt  # Move o projétil para cima.
        self.tiros = [tiro for tiro in self.tiros if tiro.y > -20]  # Remove tiros fora da tela.
        for inimigo in self.inimigos:  # Atualiza os inimigos.
            inimigo.y += inimigo.velocidade * dt  # Faz o inimigo descer.
            if inimigo.tipo == "helicoptero":  # Helicópteros patrulham de lado.
                inimigo.x += inimigo.direcao * 95 * dt  # Move lateralmente.
                if abs(inimigo.x - self.centro_rio(inimigo.y)) > self.largura_rio * 0.34:  # Verifica limite da patrulha.
                    inimigo.direcao *= -1  # Inverte o sentido.
        for tiro in list(self.tiros):  # Verifica cada tiro contra os inimigos.
            for inimigo in list(self.inimigos):  # Analisa os alvos disponíveis.
                if self._colide(tiro.x, tiro.y, 5, 12, inimigo.x, inimigo.y, inimigo.largura, inimigo.altura):  # Testa impacto.
                    self.pontos += inimigo.pontos  # Soma a pontuação do alvo.
                    self.inimigos.remove(inimigo)  # Remove o inimigo atingido.
                    if tiro in self.tiros:  # Confirma que o tiro ainda existe.
                        self.tiros.remove(tiro)  # Consome o tiro.
                    break  # Um tiro só pode destruir um alvo.
        for inimigo in list(self.inimigos):  # Verifica colisões do avião.
            if self._colide(self.jogador.x, self.jogador.y, 20, 23, inimigo.x, inimigo.y, inimigo.largura, inimigo.altura):  # Testa colisão.
                self.inimigos.remove(inimigo)  # Remove o inimigo após a colisão.
                self._perder_vida()  # Colidir custa uma vida.
        for posto in list(self.postos):  # Verifica contato com postos.
            if self._colide(self.jogador.x, self.jogador.y, 20, 23, posto.x, posto.y, posto.largura, posto.altura):  # Testa contato.
                self.jogador.combustivel = 20.0  # Reabastece o tanque.
                self.postos.remove(posto)  # O posto é usado uma única vez.
        self.inimigos = [item for item in self.inimigos if item.y < self.ALTURA + 60]  # Remove inimigos que saíram.
        self.postos = [item for item in self.postos if item.y < self.ALTURA + 50]  # Remove postos que saíram.
