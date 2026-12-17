"""Testes automatizados das regras principais do jogo."""

from jogo import Jogo  # Importa o motor sem abrir janela.


def test_jogo_comeca_com_tres_vidas_e_vinte_segundos():  # Confere estado inicial.
    jogo = Jogo(semente=1)  # Usa semente fixa.
    assert jogo.jogador.vidas == 3  # Deve começar com três vidas.
    assert jogo.jogador.combustivel == 20.0  # Tanque cheio.


def test_tempo_avanca_e_consumo_de_combustivel():  # Confere consumo.
    jogo = Jogo(semente=1)  # Cria partida.
    jogo.atualizar(1.0)  # Avança um segundo.
    assert 18.9 < jogo.jogador.combustivel < 19.1  # Deve consumir aproximadamente um segundo.


def test_disparo_respeita_quatro_por_segundo():  # Confere intervalo mínimo.
    jogo = Jogo(semente=1)  # Cria partida.
    jogo.tempo_tiro = 0.25  # Libera um disparo.
    jogo.disparar()  # Dispara.
    assert len(jogo.tiros) == 1  # Deve criar um tiro.
    jogo.disparar()  # Tenta disparar imediatamente.
    assert len(jogo.tiros) == 1  # Não pode disparar antes de 0,25 s.


def test_dificuldade_sobe_a_cada_mil_pontos():  # Confere progressão.
    jogo = Jogo(semente=1)  # Cria partida.
    jogo.pontos = 1000  # Atinge mil pontos.
    assert jogo.nivel == 1  # Deve subir um nível.
    assert jogo.largura_rio < 430  # O rio deve ficar mais estreito.


def test_colisao_reduz_vida_e_reposiciona():  # Confere penalidade de colisão.
    jogo = Jogo(semente=1)  # Cria partida.
    jogo._perder_vida()  # Simula uma colisão.
    assert jogo.jogador.vidas == 2  # Perde uma vida.
    assert jogo.jogador.x == jogo.LARGURA / 2  # Volta ao centro.
