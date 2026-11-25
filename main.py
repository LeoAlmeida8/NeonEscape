
import pygame
import random
import math
import sys

# ============================================================
# NEON ESCAPE
# Demo 2D - Python / Pygame
# ============================================================

pygame.init()

WIDTH = 1280
HEIGHT = 720
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("NEON ESCAPE | Cyber Survival")

clock = pygame.time.Clock()

# -------------------- COLORS --------------------

BG = (8, 10, 22)
DARK_PANEL = (13, 18, 35)
CYAN = (0, 230, 255)
BLUE = (55, 110, 255)
PURPLE = (155, 70, 255)
RED = (255, 65, 90)
WHITE = (235, 245, 255)
GRAY = (130, 145, 170)
GREEN = (80, 255, 170)

# -------------------- FONTS --------------------

font_title = pygame.font.SysFont("Arial", 76, bold=True)
font_large = pygame.font.SysFont("Arial", 38, bold=True)
font_medium = pygame.font.SysFont("Arial", 26, bold=True)
font_small = pygame.font.SysFont("Arial", 18)
font_tiny = pygame.font.SysFont("Arial", 14)

# -------------------- GAME STATES --------------------

MENU = "menu"
CONTROLS = "controls"
PLAYING = "playing"
PAUSED = "paused"
VICTORY = "victory"
GAME_OVER = "game_over"

state = MENU

# -------------------- PARTICLES --------------------

particles = []

for _ in range(100):
    particles.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(0, HEIGHT),
        "speed": random.uniform(0.3, 1.4),
        "size": random.randint(1, 3)
    })


def update_particles():
    for particle in particles:
        particle["y"] += particle["speed"]

        if particle["y"] > HEIGHT:
            particle["y"] = 0
            particle["x"] = random.randint(0, WIDTH)


def draw_particles():
    for particle in particles:
        pygame.draw.circle(
            screen,
            (35, 80, 125),
            (int(particle["x"]), int(particle["y"])),
            particle["size"]
        )


# -------------------- DRAWING HELPERS --------------------

def draw_text(text, font, color, x, y, center=True):
    surface = font.render(text, True, color)

    if center:
        rect = surface.get_rect(center=(x, y))
    else:
        rect = surface.get_rect(topleft=(x, y))

    screen.blit(surface, rect)
    return rect


def draw_glow_circle(x, y, radius, color):
    for extra_radius, alpha in [(16, 20), (10, 35), (5, 70)]:
        glow = pygame.Surface((radius * 2 + extra_radius * 2,
                              radius * 2 + extra_radius * 2),
                             pygame.SRCALPHA)

        pygame.draw.circle(
            glow,
            (*color, alpha),
            (glow.get_width() // 2, glow.get_height() // 2),
            radius + extra_radius
        )

        screen.blit(
            glow,
            (x - glow.get_width() // 2,
             y - glow.get_height() // 2)
        )

    pygame.draw.circle(screen, color, (x, y), radius)


def draw_grid():
    grid_size = 50

    for x in range(0, WIDTH, grid_size):
        pygame.draw.line(screen, (14, 25, 43), (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, grid_size):
        pygame.draw.line(screen, (14, 25, 43), (0, y), (WIDTH, y))


def draw_panel(rect, color=DARK_PANEL, border_color=CYAN):
    panel = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    panel.fill((*color, 225))

    screen.blit(panel, rect.topleft)

    pygame.draw.rect(screen, border_color, rect, 1, border_radius=12)


# -------------------- BUTTONS --------------------

class Button:

    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    def draw(self):
        mouse = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse)

        color = (18, 40, 65) if hovered else (12, 22, 40)
        border = CYAN if hovered else (45, 105, 140)

        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, border, self.rect, 2, border_radius=10)

        draw_text(
            self.text,
            font_medium,
            WHITE if hovered else CYAN,
            self.rect.centerx,
            self.rect.centery
        )

    def clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )


play_button = Button(490, 340, 300, 60, "INICIAR JOGO")
controls_button = Button(490, 420, 300, 60, "CONTROLES")
exit_button = Button(490, 500, 300, 60, "SAIR")

back_button = Button(490, 580, 300, 55, "VOLTAR")

# -------------------- PLAYER --------------------

player_size = 24
player_speed = 340

player = pygame.Rect(
    WIDTH // 2 - player_size // 2,
    HEIGHT // 2 - player_size // 2,
    player_size,
    player_size
)

player_x = float(player.x)
player_y = float(player.y)

player_lives = 3
crystals_collected = 0
TARGET_CRYSTALS = 10

# -------------------- CRYSTALS --------------------

crystals = []


def spawn_crystal():
    while True:
        x = random.randint(70, WIDTH - 70)
        y = random.randint(100, HEIGHT - 70)

        crystal = pygame.Rect(x, y, 16, 16)

        if crystal.colliderect(player.inflate(100, 100)):
            continue

        return crystal


def reset_crystals():
    crystals.clear()

    for _ in range(5):
        crystals.append(spawn_crystal())


# -------------------- ENEMY --------------------

enemy_size = 28
enemy_speed = 115

enemy = pygame.Rect(
    150,
    150,
    enemy_size,
    enemy_size
)

enemy_x = float(enemy.x)
enemy_y = float(enemy.y)

# -------------------- RESET GAME --------------------

def start_game():
    global state
    global player_x, player_y
    global player_lives, crystals_collected
    global enemy_x, enemy_y, enemy_speed

    player_x = WIDTH / 2
    player_y = HEIGHT / 2

    player.x = int(player_x)
    player.y = int(player_y)

    player_lives = 3
    crystals_collected = 0

    enemy_x = 120
    enemy_y = 120

    enemy.x = int(enemy_x)
    enemy.y = int(enemy_y)

    enemy_speed = 115

    reset_crystals()

    state = PLAYING


# -------------------- GAME DRAWING --------------------

def draw_player():
    # Glow
    draw_glow_circle(player.centerx, player.centery, 10, CYAN)

    # Main body
    pygame.draw.rect(
        screen,
        WHITE,
        player,
        border_radius=6
    )

    pygame.draw.rect(
        screen,
        CYAN,
        player,
        2,
        border_radius=6
    )


def draw_enemy():
    draw_glow_circle(enemy.centerx, enemy.centery, 12, RED)

    pygame.draw.rect(
        screen,
        (40, 10, 20),
        enemy,
        border_radius=6
    )

    pygame.draw.rect(
        screen,
        RED,
        enemy,
        2,
        border_radius=6
    )

    pygame.draw.circle(
        screen,
        WHITE,
        enemy.center,
        4
    )


def draw_crystals():
    for crystal in crystals:
        cx, cy = crystal.center

        points = [
            (cx, cy - 12),
            (cx + 9, cy),
            (cx, cy + 12),
            (cx - 9, cy)
        ]

        pygame.draw.polygon(screen, CYAN, points)
        pygame.draw.polygon(screen, WHITE, points, 2)


def draw_hud():
    # HUD panel
    pygame.draw.rect(
        screen,
        (10, 18, 35),
        (20, 20, WIDTH - 40, 65),
        border_radius=12
    )

    pygame.draw.rect(
        screen,
        (35, 75, 110),
        (20, 20, WIDTH - 40, 65),
        1,
        border_radius=12
    )

    draw_text(
        "NEON ESCAPE",
        font_medium,
        CYAN,
        45,
        42,
        center=False
    )

    draw_text(
        f"ENERGIA: {crystals_collected}/{TARGET_CRYSTALS}",
        font_small,
        WHITE,
        WIDTH // 2,
        43
    )

    draw_text(
        f"VIDAS: {player_lives}",
        font_medium,
        RED,
        WIDTH - 150,
        43
    )


def draw_arena():
    screen.fill(BG)

    draw_grid()
    draw_particles()

    draw_crystals()
    draw_enemy()
    draw_player()
    draw_hud()


# -------------------- MENU --------------------

def draw_menu():
    screen.fill(BG)

    draw_grid()
    draw_particles()

    # Decorative circles
    pygame.draw.circle(
        screen,
        (20, 45, 75),
        (WIDTH // 2, 210),
        150,
        1
    )

    pygame.draw.circle(
        screen,
        (25, 70, 100),
        (WIDTH // 2, 210),
        120,
        1
    )

    # Title glow
    draw_text(
        "NEON",
        font_title,
        CYAN,
        WIDTH // 2,
        170
    )

    draw_text(
        "ESCAPE",
        font_title,
        WHITE,
        WIDTH // 2,
        245
    )

    draw_text(
        "CYBER SURVIVAL",
        font_medium,
        PURPLE,
        WIDTH // 2,
        295
    )

    play_button.draw()
    controls_button.draw()
    exit_button.draw()

    draw_text(
        "COLETE ENERGIA. SOBREVIVA. ESCAPE.",
        font_small,
        GRAY,
        WIDTH // 2,
        HEIGHT - 35
    )


# -------------------- CONTROLS SCREEN --------------------

def draw_controls():
    screen.fill(BG)

    draw_grid()
    draw_particles()

    draw_text(
        "CONTROLES",
        font_large,
        CYAN,
        WIDTH // 2,
        120
    )

    panel = pygame.Rect(350, 190, 580, 350)
    draw_panel(panel)

    draw_text("W  /  A  /  S  /  D", font_medium, WHITE, WIDTH // 2, 250)
    draw_text("MOVIMENTAR O PERSONAGEM", font_small, GRAY, WIDTH // 2, 290)

    draw_text("SETAS DO TECLADO", font_medium, WHITE, WIDTH // 2, 355)
    draw_text("MOVIMENTAÇÃO ALTERNATIVA", font_small, GRAY, WIDTH // 2, 395)

    draw_text("ESC", font_medium, WHITE, WIDTH // 2, 455)
    draw_text("PAUSAR / VOLTAR AO MENU", font_small, GRAY, WIDTH // 2, 490)

    back_button.draw()


# -------------------- PAUSE SCREEN --------------------

def draw_pause():
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 175))

    screen.blit(overlay, (0, 0))

    draw_text(
        "JOGO PAUSADO",
        font_large,
        CYAN,
        WIDTH // 2,
        HEIGHT // 2 - 30
    )

    draw_text(
        "Pressione ESC para continuar",
        font_small,
        WHITE,
        WIDTH // 2,
        HEIGHT // 2 + 30
    )


# -------------------- END SCREENS --------------------

def draw_end_screen(title, subtitle, color):
    screen.fill(BG)

    draw_grid()
    draw_particles()

    draw_text(
        title,
        font_title,
        color,
        WIDTH // 2,
        HEIGHT // 2 - 80
    )

    draw_text(
        subtitle,
        font_medium,
        WHITE,
        WIDTH // 2,
        HEIGHT // 2
    )

    draw_text(
        "ENTER - JOGAR NOVAMENTE",
        font_small,
        CYAN,
        WIDTH // 2,
        HEIGHT // 2 + 80
    )

    draw_text(
        "ESC - MENU PRINCIPAL",
        font_small,
        GRAY,
        WIDTH // 2,
        HEIGHT // 2 + 120
    )


# -------------------- MAIN LOOP --------------------

running = True
dt = 0

while running:

    dt = clock.tick(FPS) / 1000

    update_particles()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # MENU
        if state == MENU:

            if play_button.clicked(event):
                start_game()

            elif controls_button.clicked(event):
                state = CONTROLS

            elif exit_button.clicked(event):
                running = False

        # CONTROLS
        elif state == CONTROLS:

            if back_button.clicked(event):
                state = MENU

        # PLAYING
        elif state == PLAYING:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    state = PAUSED

        # PAUSED
        elif state == PAUSED:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    state = PLAYING

                elif event.key == pygame.K_RETURN:
                    state = MENU

        # VICTORY / GAME OVER
        elif state in (VICTORY, GAME_OVER):

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    start_game()

                elif event.key == pygame.K_ESCAPE:
                    state = MENU

    # ========================================================
    # GAME LOGIC
    # ========================================================

    if state == PLAYING:

        keys = pygame.key.get_pressed()

        move_x = 0
        move_y = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            move_y -= 1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            move_y += 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            move_x -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            move_x += 1

        # Normalize diagonal movement
        if move_x != 0 and move_y != 0:
            move_x *= 0.7071
            move_y *= 0.7071

        player_x += move_x * player_speed * dt
        player_y += move_y * player_speed * dt

        player.x = int(player_x)
        player.y = int(player_y)

        # Arena boundaries
        player.clamp_ip(screen.get_rect())

        player_x = float(player.x)
        player_y = float(player.y)

        # Enemy pursuit
        dx = player.centerx - enemy.centerx
        dy = player.centery - enemy.centery

        distance = math.sqrt(dx * dx + dy * dy)

        if distance > 0:
            enemy_x += (dx / distance) * enemy_speed * dt
            enemy_y += (dy / distance) * enemy_speed * dt

        enemy.x = int(enemy_x)
        enemy.y = int(enemy_y)

        # Enemy collision
        if player.colliderect(enemy):

            player_lives -= 1

            # Knockback / respawn player
            player_x = WIDTH / 2
            player_y = HEIGHT / 2

            player.x = int(player_x)
            player.y = int(player_y)

            # Respawn enemy
            enemy_x = random.choice([80, WIDTH - 80])
            enemy_y = random.choice([120, HEIGHT - 120])

            enemy.x = int(enemy_x)
            enemy.y = int(enemy_y)

            if player_lives <= 0:
                state = GAME_OVER

        # Crystal collection
        for crystal in crystals[:]:

            if player.colliderect(crystal):

                crystals.remove(crystal)
                crystals_collected += 1

                crystals.append(spawn_crystal())

                # Increase difficulty
                enemy_speed += 5

                if crystals_collected >= TARGET_CRYSTALS:
                    state = VICTORY

    # ========================================================
    # RENDER
    # ========================================================

    if state == MENU:
        draw_menu()

    elif state == CONTROLS:
        draw_controls()

    elif state == PLAYING:
        draw_arena()

    elif state == PAUSED:
        draw_arena()
        draw_pause()

    elif state == VICTORY:
        draw_end_screen(
            "VITORIA!",
            "Voce escapou da arena!",
            GREEN
        )

    elif state == GAME_OVER:
        draw_end_screen(
            "GAME OVER",
            "Sua energia acabou.",
            RED
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
