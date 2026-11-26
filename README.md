# NEON ESCAPE — Cyber Survival

Jogo 2D arcade de ação e sobrevivência desenvolvido em **Python** e **Pygame**, estruturado de forma modular com carregamento de recursos via pasta `asset/`, tiro laser, dash, sistema de áudio com fallback sintetizado e suporte a compilação em executável.

---

## Objetivo do Jogo

* **Vitória:** Coletar **12 cristais** na arena.
* **Derrota:** Perder todas as **3 vidas** ao colidir com drones inimigos ou ser atingido por disparos inimigos.
* **Dinâmica de combate:** O jogador pode disparar tiros laser com a tecla `F` para destruir drones — cada abate reduz gradualmente o limite máximo de inimigos ativos na partida (até o piso mínimo definido), enquanto a velocidade e o ritmo de *spawn* aumentam conforme mais cristais são coletados[cite: 12].

---

## Controles

| Comando | Ação |
| :--- | :--- |
| `W A S D` ou `Setas` | Mover o personagem pela arena[cite: 12] |
| `F` | Disparar tiro laser na direção atual[cite: 12] |
| `SHIFT` ou `Botão Esquerdo do Mouse` | Executar Dash com curta invulnerabilidade[cite: 12] |
| `M` | Ativar ou silenciar efeitos sonoros e música de fundo[cite: 12] |
| `P` | Pausar / retomar a partida[cite: 12] |
| `R` ou `ENTER` | Reiniciar nas telas de Vitória ou Game Over[cite: 12] |
| `ESC` | Voltar ao menu principal[cite: 12] |

---

## Estrutura do Projeto

```text
neon-escape/
├── asset/              # Imagens (.png) e áudios (.wav/.ogg/.mp3)
├── code/
│   ├── __init__.py
│   ├── Background.py   # Cenário e partículas neon
│   ├── Const.py        # Constantes, cores, offsets de rotação e caminhos
│   ├── Crystal.py      # Cristais coletáveis
│   ├── Enemy.py        # Drones inimigos e disparos
│   ├── EnemyShot.py    # Projéteis inimigos
│   ├── Entity.py       # Classe base das entidades 2D
│   ├── EntityFactory.py# Fábrica de inimigos e cristais
│   ├── Game.py         # Loop principal, estados e telas
│   ├── Level.py        # Mecânicas da fase, spawns e colisões
│   ├── Menu.py         # Menu inicial, controles e HUD
│   ├── Player.py       # Movimentação, dash e disparo laser
│   ├── PlayerShot.py   # Projétil laser do jogador
│   └── SoundManager.py # Carregamento de áudio + sintetizador de fallback
├── .gitignore
├── main.py             # Ponto de entrada da aplicação
├── requirements.txt
└── setup.py
