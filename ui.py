"""Janelas e telas do River Strike usando PySide6."""

from PySide6.QtCore import Qt  # Alinhamento e políticas de foco.
from PySide6.QtGui import QFont  # Tipografia.
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QStackedWidget, QLineEdit, QHBoxLayout)  # Componentes.
from jogo import Jogo  # Motor do jogo.
from placar import Placar  # Persistência do placar.
from cena import Cena  # Área de jogo.


class JanelaPrincipal(QMainWindow):  # Janela principal com menu, jogo e fim.
    def __init__(self):  # Inicializa a aplicação.
        super().__init__()  # Inicializa QMainWindow.
        self.setWindowTitle("River Strike - 8-bit")  # Define o título.
        self.setMinimumSize(760, 780)  # Define tamanho mínimo da janela.
        self.setStyleSheet("QMainWindow, QWidget { background:#08111f; color:#e8f5ff; } QLabel { color:#d9eafa; } QPushButton { background:#08b9d3; color:#061321; border:0; padding:12px 24px; font-weight:bold; border-radius:6px; } QPushButton:hover { background:#39d8e8; } QLineEdit { background:#17263a; border:1px solid #08b9d3; padding:9px; color:white; }")  # Tema arcade.
        self.placar = Placar()  # Carrega placar sem falhar se JSON não existir.
        self.jogo = Jogo()  # Cria o motor do jogo.
        self.telas = QStackedWidget()  # Controla as telas.
        self.setCentralWidget(self.telas)  # Define o widget central.
        self.tela_menu = self._montar_menu()  # Monta o menu inicial.
        self.cena = Cena(self.jogo, self.mostrar_fim)  # Cria a cena de jogo.
        self.tela_fim = self._montar_fim()  # Monta a tela final.
        self.telas.addWidget(self.tela_menu)  # Adiciona menu.
        self.telas.addWidget(self.cena)  # Adiciona jogo.
        self.telas.addWidget(self.tela_fim)  # Adiciona fim.
        self.telas.setCurrentWidget(self.tela_menu)  # Abre no menu.

    def _titulo(self, texto, tamanho=30):  # Cria título padronizado.
        label = QLabel(texto)  # Cria rótulo.
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        label.setFont(QFont("Consolas", tamanho, QFont.Weight.Bold))  # Fonte arcade.
        label.setStyleSheet("color:#12c9e5; padding:12px;")  # Cor ciano.
        return label  # Devolve o título.

    def _montar_menu(self):  # Cria a tela inicial.
        widget = QWidget()  # Cria página.
        layout = QVBoxLayout(widget)  # Organiza verticalmente.
        layout.setContentsMargins(45, 35, 45, 35)  # Define margens.
        layout.addStretch()  # Espaço superior.
        layout.addWidget(self._titulo("RIVER STRIKE", 34))  # Título principal.
        subtitulo = QLabel("SUBA O RIO • DESTRUA OS ALVOS • REABASTEÇA")  # Descrição.
        subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        subtitulo.setStyleSheet("color:#9bb9d2; letter-spacing:2px;")  # Estilo.
        layout.addWidget(subtitulo)  # Adiciona descrição.
        layout.addSpacing(28)  # Espaço.
        jogar = QPushButton("INICIAR JOGO")  # Botão iniciar.
        jogar.clicked.connect(self.iniciar_jogo)  # Liga botão ao início.
        jogar.setMinimumHeight(52)  # Aumenta botão.
        layout.addWidget(jogar)  # Adiciona botão.
        controles = QLabel("CONTROLES\n← → ↑ ↓  Mover o avião\nESPAÇO  Atirar (máximo 4 tiros por segundo)")  # Instruções.
        controles.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        controles.setStyleSheet("font-size:15px; line-height:1.5; padding:20px;")  # Estilo.
        layout.addWidget(controles)  # Adiciona instruções.
        layout.addWidget(self._titulo("MELHORES PONTUAÇÕES", 17))  # Título do placar.
        layout.addWidget(self._texto_placar())  # Exibe classificação.
        layout.addStretch()  # Espaço inferior.
        rodape = QLabel("RIVER STRIKE  •  PYTHON + PYSIDE6")  # Rodapé.
        rodape.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        rodape.setStyleSheet("color:#607c96;")  # Cor discreta.
        layout.addWidget(rodape)  # Adiciona rodapé.
        return widget  # Devolve a página.

    def _texto_placar(self):  # Gera texto com as cinco melhores pontuações.
        if not self.placar.pontuacoes:  # Verifica se há resultados.
            texto = "Ainda não há pontuações."  # Mensagem inicial.
        else:  # Formata resultados existentes.
            texto = "\n".join(f"{i}. {item['nome']}  —  {item['pontos']} pontos" for i, item in enumerate(self.placar.pontuacoes, 1))  # Linhas.
        label = QLabel(texto)  # Cria rótulo.
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        label.setStyleSheet("color:#c5d8e8; font-family:Consolas; padding:8px;")  # Estilo.
        return label  # Retorna rótulo.

    def _montar_fim(self):  # Cria a tela de fim de jogo.
        widget = QWidget()  # Cria página.
        layout = QVBoxLayout(widget)  # Layout vertical.
        layout.setContentsMargins(60, 60, 60, 60)  # Margens.
        layout.addStretch()  # Espaço superior.
        layout.addWidget(self._titulo("FIM DE JOGO", 34))  # Título.
        self.resultado = QLabel("Sua pontuação: 0")  # Resultado da partida.
        self.resultado.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        self.resultado.setFont(QFont("Consolas", 18, QFont.Weight.Bold))  # Fonte.
        layout.addWidget(self.resultado)  # Adiciona resultado.
        layout.addSpacing(20)  # Espaço.
        nome_label = QLabel("Digite seu nome para salvar a pontuação:")  # Instrução.
        nome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)  # Centraliza.
        layout.addWidget(nome_label)  # Adiciona instrução.
        self.campo_nome = QLineEdit()  # Campo de nome.
        self.campo_nome.setMaxLength(16)  # Limita tamanho do nome.
        self.campo_nome.setPlaceholderText("Seu nome")  # Texto de ajuda.
        layout.addWidget(self.campo_nome)  # Adiciona campo.
        salvar = QPushButton("SALVAR PONTUAÇÃO")  # Botão salvar.
        salvar.clicked.connect(self.salvar_resultado)  # Liga ação.
        layout.addWidget(salvar)  # Adiciona botão.
        menu = QPushButton("VOLTAR AO MENU")  # Botão menu.
        menu.clicked.connect(self.voltar_menu)  # Liga ação.
        layout.addWidget(menu)  # Adiciona botão.
        layout.addStretch()  # Espaço inferior.
        return widget  # Devolve página.

    def iniciar_jogo(self):  # Inicia ou reinicia uma partida.
        self.jogo.reiniciar()  # Reseta todos os dados.
        self.cena.iniciar()  # Reinicia relógio e foco.
        self.telas.setCurrentWidget(self.cena)  # Mostra o jogo.
        self.cena.setFocus()  # Garante foco no teclado.

    def mostrar_fim(self):  # Abre a tela de fim quando as vidas acabam.
        self.resultado.setText(f"Sua pontuação: {self.jogo.pontos}")  # Mostra pontuação.
        self.campo_nome.clear()  # Limpa o campo.
        self.telas.setCurrentWidget(self.tela_fim)  # Mostra tela final.

    def salvar_resultado(self):  # Salva a pontuação digitada.
        self.placar.adicionar(self.campo_nome.text(), self.jogo.pontos)  # Atualiza JSON.
        self.telas.removeWidget(self.tela_menu)  # Remove menu antigo.
        self.tela_menu = self._montar_menu()  # Reconstrói menu com placar atualizado.
        self.telas.insertWidget(0, self.tela_menu)  # Insere menu atualizado.
        self.voltar_menu()  # Retorna ao menu.

    def voltar_menu(self):  # Volta para a tela inicial.
        self.jogo.ativo = False  # Para a simulação.
        self.telas.setCurrentWidget(self.tela_menu)  # Mostra menu.
