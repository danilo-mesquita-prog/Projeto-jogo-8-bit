# River Strike — PySide6

Jogo de ação 8-bit com rolagem vertical, desenvolvido em Python e PySide6.
A lógica do jogo fica separada da interface, e o placar é salvo em JSON.

## 1. Requisitos

- Python 3.10 ou superior (recomendado Python 3.12).
- Windows, Linux ou macOS com suporte a interface gráfica.

## 2. Instalação

Abra o terminal dentro da pasta do projeto e execute:

```bash
python -m pip install -r requirements.txt
```

Ou instale os pacotes diretamente:

```bash
python -m pip install PySide6 pytest
```

## 3. Como executar

```bash
python main.py
```

## 4. Controles

| Tecla | Ação |
|---|---|
| Setas do teclado | Movimentar o avião |
| Barra de espaço | Atirar (até 4 tiros por segundo) |

O avião continua na última direção escolhida mesmo após soltar a tecla; pressione outra seta para mudar a direção ou a seta para baixo para parar.

## 5. Regras do jogo

- O jogador começa com 3 vidas e 20 segundos de combustível.
- Colidir com inimigos ou com as margens do rio custa uma vida.
- Quando o tanque esvazia, o jogador perde uma vida.
- Passar sobre um posto de combustível enche o tanque.
- Navio vale 30 pontos; helicóptero vale 60; ponte vale 500.
- A cada 1.000 pontos, o cenário fica mais rápido, surgem inimigos com maior frequência e o rio fica mais estreito.
- As cinco maiores pontuações são salvas no arquivo `placar.json`.
- Se o arquivo do placar não existir ou estiver corrompido, o jogo abre normalmente.

## 6. Testes

Execute:

```bash
python -m pytest
```

Os testes verificam estado inicial, consumo de combustível, cadência de tiro,
progressão da dificuldade, colisões e persistência do placar.

## 7. Organização dos arquivos

- `entidades.py`: estruturas de dados do jogador, tiros, inimigos e postos.
- `jogo.py`: regras, colisões, tempo, geração de inimigos e combustível. Não importa PySide6.
- `placar.py`: leitura e gravação das cinco melhores pontuações. Não importa PySide6.
- `sprites.py`: desenho dos sprites 8-bit com retângulos.
- `cena.py`: renderização, teclado e temporizador do jogo.
- `ui.py`: menu, tela de jogo e tela de fim.
- `main.py`: inicialização da aplicação.
- `tests/`: testes automatizados da lógica e do placar.

## 8. Observação sobre a adaptação

O enunciado original pede Flet e `flet.canvas`. Nesta versão, a interface foi
adaptada para **PySide6**, usando `QPainter` para desenhar os sprites e o cenário.
As regras e a persistência permanecem separadas da interface gráfica.
