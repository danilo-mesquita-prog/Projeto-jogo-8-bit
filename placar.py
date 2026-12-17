"""Persistência do placar; este módulo não importa bibliotecas gráficas."""

import json  # Lê e grava o arquivo JSON.
from pathlib import Path  # Manipula caminhos de arquivos com segurança.


class Placar:  # Gerencia as cinco melhores pontuações.
    def __init__(self, caminho="placar.json"):  # Recebe o arquivo que guarda o placar.
        self.caminho = Path(caminho)  # Converte o caminho para um objeto Path.
        self.pontuacoes = self.carregar()  # Tenta recuperar as pontuações anteriores.

    def carregar(self):  # Lê o arquivo sem impedir o jogo de abrir se houver problema.
        try:  # Protege a abertura contra arquivo ausente ou corrompido.
            dados = json.loads(self.caminho.read_text(encoding="utf-8"))  # Lê o JSON.
            validas = []  # Cria a lista limpa de resultados.
            for item in dados:  # Analisa cada resultado salvo.
                nome = str(item.get("nome", "Jogador"))[:16]  # Limita o nome exibido.
                pontos = int(item.get("pontos", 0))  # Garante que a pontuação seja inteira.
                if pontos >= 0:  # Descarta pontuações inválidas.
                    validas.append({"nome": nome, "pontos": pontos})  # Guarda o resultado.
            return sorted(validas, key=lambda item: item["pontos"], reverse=True)[:5]  # Mantém os cinco melhores.
        except (OSError, ValueError, TypeError, AttributeError):  # Trata arquivo ausente ou JSON inválido.
            return []  # Começa com placar vazio sem interromper o jogo.

    def adicionar(self, nome, pontos):  # Registra uma partida concluída.
        nome = (str(nome).strip() or "Jogador")[:16]  # Normaliza o nome do jogador.
        self.pontuacoes.append({"nome": nome, "pontos": max(0, int(pontos))})  # Adiciona o resultado.
        self.pontuacoes.sort(key=lambda item: item["pontos"], reverse=True)  # Ordena do maior para o menor.
        self.pontuacoes = self.pontuacoes[:5]  # Mantém somente as cinco melhores.
        try:  # Tenta persistir os dados no disco.
            self.caminho.parent.mkdir(parents=True, exist_ok=True)  # Cria a pasta se necessário.
            self.caminho.write_text(json.dumps(self.pontuacoes, ensure_ascii=False, indent=4), encoding="utf-8")  # Grava JSON legível.
        except OSError:  # Evita que falhas de escrita fechem o jogo.
            pass  # O placar continua disponível durante esta execução.
        return self.pontuacoes  # Retorna a classificação atual.
