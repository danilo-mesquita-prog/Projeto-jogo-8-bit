"""Entidades e estruturas de dados do River Strike; este módulo não depende de Qt."""

from dataclasses import dataclass  # Define entidades simples com menos código.
from typing import Optional  # Permite indicar referências que podem estar vazias.


@dataclass
class Jogador:  # Guarda a posição e o estado do avião do jogador.
    x: float = 320.0  # Posição horizontal no cenário.
    y: float = 500.0  # Posição vertical no cenário.
    largura: int = 24  # Largura aproximada do sprite.
    altura: int = 28  # Altura aproximada do sprite.
    vidas: int = 3  # O jogo começa com três vidas.
    combustivel: float = 20.0  # O tanque dura vinte segundos.
    invulneravel: float = 0.0  # Tempo de proteção após uma colisão.


@dataclass
class Tiro:  # Representa um projétil disparado pelo avião.
    x: float  # Centro horizontal do tiro.
    y: float  # Centro vertical do tiro.
    velocidade: float = 430.0  # Velocidade vertical do projétil.


@dataclass
class Inimigo:  # Representa navio, helicóptero ou ponte.
    tipo: str  # Tipo visual e pontuação do inimigo.
    x: float  # Posição horizontal.
    y: float  # Posição vertical.
    largura: float  # Largura da área de colisão.
    altura: float  # Altura da área de colisão.
    velocidade: float  # Velocidade de descida.
    pontos: int  # Pontos concedidos ao destruir o inimigo.
    direcao: float = 1.0  # Direção horizontal do helicóptero.
    fase: float = 0.0  # Fase auxiliar para movimentos laterais.


@dataclass
class Posto:  # Representa um posto de combustível no rio.
    x: float  # Posição horizontal.
    y: float  # Posição vertical.
    largura: float = 30.0  # Largura do posto.
    altura: float = 28.0  # Altura do posto.
    quantidade: float = 20.0  # Combustível recuperado ao passar sobre ele.
