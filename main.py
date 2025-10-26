import pgzrun
import random
from pgzero.actor import Actor

# ===========================================
# 1. Definindo Constantes e Configurações
# ===========================================
WIDTH = 800
HEIGHT = 600

INITIAL_X_BUTTON = WIDTH // 2
INITIAL_Y_BUTTON = HEIGHT // 5

GHOST_SPEED = 5
GHOST_FREQUENCY = 100
DINO_INITIAL_Y = HEIGHT - 100
DINO_JUMP_VELOCITY = -20
GRAVITY = 1
MAX_GHOST = 2

menu_state = "main"
sound_on = True

# ===========================================
# 2. Definindo Ativos (Botões e Sons)
# ===========================================
start_button = Actor('power.png', (INITIAL_X_BUTTON, INITIAL_Y_BUTTON))
exit_button = Actor('exit.png', (INITIAL_X_BUTTON, INITIAL_Y_BUTTON * 2))
sound_button = Actor('audio-on.png', (750, 35))

def start_music():
    if sound_on:
        music.play("introduction")
        music.set_volume(1)

start_music()

# ===========================================
# 3. Funções de Desenho e Atualização
# ===========================================
def draw_menu():
    screen.clear()
    screen.draw.text("Run Dino Run", center=(INITIAL_X_BUTTON, INITIAL_Y_BUTTON - 75), fontsize=40, color="white")
    start_button.draw()
    exit_button.draw()
    sound_button.draw()

    screen.draw.text("Start", center=(INITIAL_X_BUTTON, INITIAL_Y_BUTTON + 50), fontsize=26, color="white")
    screen.draw.text("Exit", center=(INITIAL_X_BUTTON, INITIAL_Y_BUTTON * 2 + 50), fontsize=26, color="white")

def draw_game():
    screen.clear()
    screen.fill((0, 0, 0))
    dino.draw()

    for ghost in ghosts:
        ghost.draw()

    screen.draw.text(f'Score: {score}', (10, 10), fontsize=30, color="white")

def update_game():
    global jumping, dino_y_velocity, score, ghost_speed, ghost_frequency, current_run_frame

    # Animação de corrida
    if not jumping:
        dino.image = f'hero-run-{current_run_frame}.png'
        current_run_frame += 1
        if current_run_frame > 4:
            current_run_frame = 1

    if jumping:
        dino.y += dino_y_velocity
        dino_y_velocity += GRAVITY

    if dino.y >= DINO_INITIAL_Y:
        dino.y = DINO_INITIAL_Y
        dino_y_velocity = 0
        jumping = False

    for ghost in ghosts:
        ghost.x -= ghost_speed

    # Remove ghosts que saíram da tela
    ghosts[:] = [ghost for ghost in ghosts if ghost.x > -20]

    # Gera novos ghosts com uma chance, mas controla o número máximo na tela
    if len(ghosts) < MAX_GHOST and random.randint(0, ghost_frequency) == 0:
        ghost_height = random.randint(50, 100)
        new_ghost = Actor('character-ghost.png', (WIDTH, HEIGHT - ghost_height))
        ghosts.append(new_ghost)

    # Checa colisão entre o Dino e os ghosts
    for ghost in ghosts:
        if dino.colliderect(ghost):
            restart_game()

    # Incrementa a pontuação
    score += 1

# ===========================================
# 4. Funções de Interação (Eventos de Mouse)
# ===========================================
def handle_menu_click(pos):
    global menu_state, sound_on
    if start_button.collidepoint(pos):
        menu_state = "game"
    elif exit_button.collidepoint(pos):
        exit()
    elif sound_button.collidepoint(pos):
        sound_on = not sound_on
        if sound_on:
            sound_button.image = 'audio-on.png'
            start_music()
        else:
            sound_button.image = 'audio-off.png'
            music.set_volume(0)

def on_mouse_down(pos):
    global menu_state, sound_on
    if menu_state == "main":
        handle_menu_click(pos)

# ===========================================
# 5. Controle do Fluxo (Menu vs Jogo)
# ===========================================
def draw():
    if menu_state == "main":
        draw_menu()
    elif menu_state == "game":
        draw_game()

def update():
    if menu_state == "game":
        update_game()

# ===========================================
# 6. Função Principal e Eventos
# ===========================================
def on_key_down(key):
    global jumping, dino_y_velocity, menu_state

    if key == keys.SPACE and not jumping:
        jumping = True
        dino_y_velocity = DINO_JUMP_VELOCITY
    if key == keys.P and menu_state != "main":
        menu_state = "main"

# ===========================================
# 7. Dino e Jogo
# ===========================================
dino = Actor('hero-run-1.png', (100, DINO_INITIAL_Y))

current_run_frame = 1 
score = 0
dino_y_velocity = 0
jumping = False

ghost_speed = GHOST_SPEED
ghost_frequency = GHOST_FREQUENCY
ghosts = []

def restart_game():
    global score, ghost_speed, ghost_frequency, ghosts, dino_y_velocity, jumping, current_run_frame
    score = 0
    ghost_speed = GHOST_SPEED
    ghost_frequency = GHOST_FREQUENCY
    ghosts.clear()
    dino.y = DINO_INITIAL_Y
    dino_y_velocity = 0
    jumping = False
    current_run_frame = 1

pgzrun.go()
