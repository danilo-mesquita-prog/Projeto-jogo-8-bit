"""Ponto de entrada do River Strike."""

import sys  # Permite acessar argumentos e encerrar a aplicação.
from PySide6.QtWidgets import QApplication  # Aplicação Qt.
from ui import JanelaPrincipal  # Janela principal.


def main():  # Inicializa e executa o programa.
    app = QApplication(sys.argv)  # Cria a aplicação gráfica.
    app.setStyle("Fusion")  # Usa estilo consistente entre sistemas.
    janela = JanelaPrincipal()  # Cria a janela do jogo.
    janela.show()  # Exibe a janela.
    sys.exit(app.exec())  # Inicia o loop de eventos.


if __name__ == "__main__":  # Executa somente quando chamado diretamente.
    main()  # Inicia o jogo.
