"""Testes da persistência JSON do placar."""

import json  # Lê o arquivo de teste.
from placar import Placar  # Importa persistência.


def test_placar_ausente_nao_impede_abertura(tmp_path):  # Arquivo ausente.
    placar = Placar(tmp_path / "inexistente.json")  # Cria placar sem arquivo.
    assert placar.pontuacoes == []  # Deve começar vazio.


def test_placar_salva_apenas_cinco_melhores(tmp_path):  # Limite de cinco resultados.
    caminho = tmp_path / "placar.json"  # Caminho temporário.
    placar = Placar(caminho)  # Cria placar.
    for pontos in [10, 80, 30, 100, 20, 70]:  # Insere seis resultados.
        placar.adicionar("Teste", pontos)  # Salva cada pontuação.
    dados = json.loads(caminho.read_text(encoding="utf-8"))  # Abre JSON gravado.
    assert len(dados) == 5  # Deve haver somente cinco.
    assert dados[0]["pontos"] == 100  # Maior pontuação primeiro.


def test_json_corrompido_e_ignorado(tmp_path):  # Arquivo inválido.
    caminho = tmp_path / "placar.json"  # Caminho temporário.
    caminho.write_text("{ erro", encoding="utf-8")  # Grava conteúdo inválido.
    placar = Placar(caminho)  # Abre sem lançar exceção.
    assert placar.pontuacoes == []  # Deve recuperar como placar vazio.
