"""Desenho em pixel art usando somente formas do QPainter."""

from PySide6.QtCore import QRectF  # Define retângulos de desenho.
from PySide6.QtGui import QColor, QBrush, QPen  # Fornece cores e pincéis.


def bloco(painter, x, y, largura, altura, cor):  # Desenha um retângulo sem suavização.
    painter.fillRect(QRectF(x, y, largura, altura), QColor(cor))  # Pinta um bloco colorido.


def desenhar_jogador(p, x, y):  # Desenha o avião do jogador em pixel art.
    bloco(p, x - 4, y - 17, 8, 34, "#d9f4ff")  # Fuselagem central.
    bloco(p, x - 17, y - 3, 34, 8, "#19d3e6")  # Asas.
    bloco(p, x - 10, y - 12, 20, 5, "#19d3e6")  # Asa superior.
    bloco(p, x - 3, y - 22, 6, 7, "#f8fbff")  # Nariz do avião.
    bloco(p, x - 11, y + 11, 22, 5, "#1485b8")  # Estabilizador traseiro.
    bloco(p, x - 2, y - 8, 4, 9, "#26364c")  # Cockpit escuro.


def desenhar_navio(p, x, y):  # Desenha um navio inimigo.
    bloco(p, x - 18, y - 7, 36, 17, "#a94e32")  # Casco.
    bloco(p, x - 11, y - 15, 22, 9, "#e5c68a")  # Convés.
    bloco(p, x - 3, y - 22, 6, 8, "#f3e5bd")  # Cabine.
    bloco(p, x - 22, y + 10, 44, 3, "#f0b84d")  # Esteira de água.


def desenhar_helicoptero(p, x, y):  # Desenha um helicóptero inimigo.
    bloco(p, x - 11, y - 6, 22, 13, "#e7c34e")  # Corpo.
    bloco(p, x - 4, y - 12, 8, 7, "#d9f4ff")  # Cabine.
    bloco(p, x - 22, y - 17, 44, 3, "#e7c34e")  # Rotor.
    bloco(p, x + 10, y - 2, 10, 4, "#e7c34e")  # Cauda.
    bloco(p, x - 8, y + 8, 16, 3, "#e7c34e")  # Trem de pouso.


def desenhar_ponte(p, x, y, largura):  # Desenha uma ponte atravessando o rio.
    bloco(p, x - largura / 2, y - 10, largura, 20, "#b96c43")  # Estrutura principal.
    bloco(p, x - largura / 2, y - 13, largura, 5, "#f0c36b")  # Faixa superior.
    for px in range(int(x - largura / 2 + 8), int(x + largura / 2), 24):  # Desenha pilares.
        bloco(p, px, y - 17, 5, 34, "#74452f")  # Pilar vertical.


def desenhar_posto(p, x, y):  # Desenha o posto de combustível.
    bloco(p, x - 14, y - 12, 28, 24, "#e6e7e8")  # Estrutura.
    bloco(p, x - 9, y - 7, 18, 8, "#19d3e6")  # Letreiro.
    bloco(p, x - 5, y + 3, 10, 7, "#e6a83c")  # Bomba.
