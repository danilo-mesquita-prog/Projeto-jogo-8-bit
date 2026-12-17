"""Widget de jogo: temporizador, teclado e renderização com QPainter."""

from PySide6.QtCore import Qt, QTimer, QElapsedTimer  # Controles de tempo e teclado.
from PySide6.QtGui import QColor, QFont, QPainter, QPen  # Recursos de desenho.
from PySide6.QtWidgets import QWidget  # Widget base do cenário.
from sprites import desenhar_jogador, desenhar_navio, desenhar_helicoptero, desenhar_ponte, desenhar_posto, bloco  # Sprites do jogo.


class Cena(QWidget):  # Área de jogo com resolução lógica de 640 por 700.
    def __init__(self, jogo, ao_fim, parent=None):  # Recebe o motor e callback de fim.
        super().__init__(parent)  # Inicializa QWidget.
        self.jogo = jogo  # Guarda a lógica independente da interface.
        self.ao_fim = ao_fim  # Função chamada quando a partida termina.
        self.setMinimumSize(640, 700)  # Define tamanho mínimo confortável.
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)  # Permite receber teclas.
        self.relogio = QElapsedTimer()  # Mede o intervalo entre quadros.
        self.relogio.start()  # Inicia o relógio.
        self.timer = QTimer(self)  # Cria o laço gráfico.
        self.timer.timeout.connect(self._atualizar)  # Liga o timer à atualização.
        self.timer.start(16)  # Aproxima 60 quadros por segundo.

    def iniciar(self):  # Reinicia o relógio visual e foca o teclado.
        self.relogio.restart()  # Evita um salto de tempo ao começar.
        self.setFocus()  # Direciona o teclado para a cena.

    def _atualizar(self):  # Atualiza o jogo e solicita redesenho.
        dt = min(self.relogio.restart() / 1000.0, 0.1)  # Limita pausas grandes.
        if self.jogo.ativo:  # Atualiza somente durante a partida.
            self.jogo.atualizar(dt)  # Avança a lógica do jogo.
            if self.jogo.fim:  # Detecta o fim da partida.
                self.ao_fim()  # Avisa a janela principal.
        self.update()  # Solicita nova pintura.

    def keyPressEvent(self, event):  # Trata as teclas pressionadas.
        if event.isAutoRepeat():  # Evita efeitos duplicados do auto-repeat.
            event.accept()  # Consome o evento repetido.
            return  # Sai.
        tecla = event.key()  # Obtém a tecla.
        if tecla == Qt.Key.Key_Left:  # Seta esquerda.
            self.jogo.definir_direcao(-1, 0)  # Mantém o avião indo para a esquerda.
        elif tecla == Qt.Key.Key_Right:  # Seta direita.
            self.jogo.definir_direcao(1, 0)  # Mantém o avião indo para a direita.
        elif tecla == Qt.Key.Key_Up:  # Seta para cima.
            self.jogo.definir_direcao(0, -1)  # Mantém o avião subindo.
        elif tecla == Qt.Key.Key_Down:  # Seta para baixo.
            self.jogo.definir_direcao(0, 0)  # A seta para baixo interrompe o deslocamento.
        elif tecla == Qt.Key.Key_Space:  # Barra de espaço.
            self.jogo.definir_disparo(True)  # Ativa disparo contínuo.
        else:  # Outras teclas.
            super().keyPressEvent(event)  # Mantém comportamento padrão.
            return  # Sai.
        event.accept()  # Marca evento como tratado.

    def keyReleaseEvent(self, event):  # Trata quando as teclas são soltas.
        if event.key() == Qt.Key.Key_Space:  # Soltou a barra de espaço.
            self.jogo.definir_disparo(False)  # Para os disparos.
        super().keyReleaseEvent(event)  # Encaminha o evento.

    def paintEvent(self, event):  # Desenha o cenário inteiro.
        p = QPainter(self)  # Cria o pintor.
        p.setRenderHint(QPainter.RenderHint.Antialiasing, False)  # Mantém aparência pixelada.
        escala = min(self.width() / 640, self.height() / 700)  # Calcula escala proporcional.
        ox = (self.width() - 640 * escala) / 2  # Centraliza horizontalmente.
        oy = (self.height() - 700 * escala) / 2  # Centraliza verticalmente.
        p.translate(ox, oy)  # Move a origem.
        p.scale(escala, escala)  # Ajusta para a resolução lógica.
        p.fillRect(0, 0, 640, 700, QColor("#071522"))  # Fundo escuro.
        p.setPen(Qt.PenStyle.NoPen)  # Desativa contorno.
        p.setBrush(QColor("#173d35"))  # Cor das margens.
        p.drawRect(0, 0, 640, 700)  # Preenche a área com terra.
        pontos_esq = []  # Pontos da margem esquerda.
        pontos_dir = []  # Pontos da margem direita.
        for y in range(-20, 740, 10):  # Amostra o rio em intervalos.
            centro = self.jogo.centro_rio(y)  # Centro sinuoso.
            metade = self.jogo.largura_rio / 2  # Metade da largura.
            pontos_esq.append((centro - metade, y))  # Guarda margem esquerda.
            pontos_dir.append((centro + metade, y))  # Guarda margem direita.
        from PySide6.QtGui import QPolygonF  # Importa polígono para preencher o rio.
        from PySide6.QtCore import QPointF  # Importa ponto flutuante.
        poligono = QPolygonF([QPointF(x, y) for x, y in pontos_esq + list(reversed(pontos_dir))])  # Monta o leito do rio.
        p.setBrush(QColor("#126b86"))  # Define água azul.
        p.drawPolygon(poligono)  # Desenha o rio.
        p.setPen(QPen(QColor("#c2a66a"), 5))  # Define contorno das margens.
        p.drawPolyline(QPolygonF([QPointF(x, y) for x, y in pontos_esq]))  # Margem esquerda.
        p.drawPolyline(QPolygonF([QPointF(x, y) for x, y in pontos_dir]))  # Margem direita.
        p.setPen(Qt.PenStyle.NoPen)  # Remove contornos posteriores.
        for y in range(0, 700, 48):  # Desenha pequenas ondas.
            cx = self.jogo.centro_rio(y + (self.jogo.tempo * 90) % 48)  # Ondas acompanham a rolagem.
            bloco(p, cx - 32, y, 12, 3, "#2a91a5")  # Onda curta.
            bloco(p, cx + 18, y + 17, 18, 3, "#2a91a5")  # Outra onda.
        for posto in self.jogo.postos:  # Desenha os postos.
            desenhar_posto(p, posto.x, posto.y)  # Sprite do posto.
        for inimigo in self.jogo.inimigos:  # Desenha inimigos.
            if inimigo.tipo == "navio":  # Navio.
                desenhar_navio(p, inimigo.x, inimigo.y)  # Sprite do navio.
            elif inimigo.tipo == "helicoptero":  # Helicóptero.
                desenhar_helicoptero(p, inimigo.x, inimigo.y)  # Sprite do helicóptero.
            else:  # Ponte.
                desenhar_ponte(p, inimigo.x, inimigo.y, inimigo.largura)  # Sprite da ponte.
        for tiro in self.jogo.tiros:  # Desenha os disparos.
            bloco(p, tiro.x - 2, tiro.y - 7, 4, 14, "#fff27a")  # Projétil amarelo.
        if self.jogo.jogador.invulneravel <= 0 or int(self.jogo.tempo * 12) % 2 == 0:  # Pisca após colisão.
            desenhar_jogador(p, self.jogo.jogador.x, self.jogo.jogador.y)  # Desenha o avião.
        self._desenhar_hud(p)  # Desenha pontuação, vidas e combustível.
        p.end()  # Finaliza a pintura.

    def _desenhar_hud(self, p):  # Desenha a interface durante a partida.
        p.fillRect(0, 0, 640, 48, QColor(5, 13, 25, 220))  # Fundo do HUD.
        p.setPen(QColor("#e7f5ff"))  # Cor do texto.
        p.setFont(QFont("Consolas", 14, QFont.Weight.Bold))  # Fonte estilo arcade.
        p.drawText(18, 29, f"PONTOS: {self.jogo.pontos:05d}")  # Pontuação.
        p.drawText(240, 29, f"VIDAS: {self.jogo.jogador.vidas}")  # Vidas.
        p.drawText(365, 29, "COMBUSTÍVEL")  # Rótulo do tanque.
        p.fillRect(485, 16, 135, 15, QColor("#293849"))  # Fundo da barra.
        largura = 135 * max(0, self.jogo.jogador.combustivel) / 20  # Calcula o preenchimento.
        cor = "#55df91" if largura > 40 else "#efb64e"  # Alerta visual quando baixo.
        p.fillRect(485, 16, int(largura), 15, QColor(cor))  # Barra de combustível.
        p.setPen(QColor("#c2d8e7"))  # Cor secundária.
        p.setFont(QFont("Consolas", 9))  # Fonte menor.
        p.drawText(18, 680, f"NÍVEL {self.jogo.nivel + 1}  |  SETAS: MOVER  |  ESPAÇO: ATIRAR")  # Ajuda.
