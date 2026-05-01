import pygame
from Pokemon import Pokemon

# Initialisation de Pygame
pygame.init()

# Dimensions de la fenêtre
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Combat Pokémon")

# Couleurs
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Charger les images
background_img = pygame.image.load("background.png").convert()
player_pokemon_img = pygame.image.load("player_pokemon.png").convert_alpha()
enemy_pokemon_img = pygame.image.load("enemy_pokemon.png").convert_alpha()

# Charger les polices
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)

# Déclarer screen, SCREEN_WIDTH, et SCREEN_HEIGHT comme variables globales
def scale_images():
    global SCREEN_WIDTH, SCREEN_HEIGHT, background_img, player_pokemon_img, enemy_pokemon_img
    # Redimensionner l'image de fond pour remplir la fenêtre
    background_img = pygame.transform.scale(background_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
    # Redimensionner les images des Pokémon
    player_pokemon_img = pygame.transform.scale(player_pokemon_img, (int(SCREEN_WIDTH * 0.2), int(SCREEN_HEIGHT * 0.4)))
    enemy_pokemon_img = pygame.transform.scale(enemy_pokemon_img, (int(SCREEN_WIDTH * 0.2), int(SCREEN_HEIGHT * 0.4)))

# Classe pour gérer les barres de PV
def draw_health_bar(pokemon, x, y):
    # Calculer la largeur de la barre en fonction des PV actuels
    bar_length = 150
    health_percentage = pokemon.get_pv() / 100  # Suppose que le max des PV est 100 pour cet exemple
    current_bar_length = bar_length * health_percentage

    # Dessiner la barre de PV
    pygame.draw.rect(screen, RED, (x, y, bar_length, 20))  # Barre rouge (PV max)
    pygame.draw.rect(screen, GREEN, (x, y, current_bar_length, 20))  # Barre verte (PV actuels)

# Afficher les informations du Pokémon
def draw_pokemon_info(pokemon, x, y):
    name_text = font.render(pokemon.get_nom(), True, BLACK)
    screen.blit(name_text, (x, y))
    draw_health_bar(pokemon, x, y + 40)

# Afficher les messages (par exemple, pour les actions du combat)
def display_message(message, x, y):
    message_text = small_font.render(message, True, BLACK)
    screen.blit(message_text, (x, y))

# Boucle principale
def main():
    global screen  # Déclarer que nous utilisons la variable globale screen
    global SCREEN_WIDTH, SCREEN_HEIGHT  # Déclarer que nous utilisons les variables globales

    # Créer des Pokémon pour le joueur et l'adversaire
    dracaufeu = Pokemon("Dracaufeu", 78, 84, 78, 100, 80)
    flamiaou = Pokemon("Flamiaou", 45, 65, 40, 70, 80)

    running = True
    clock = pygame.time.Clock()

    # Variables pour le message de combat
    combat_message = ""
    combat_phase = 0

    # Initialiser les images en fonction de la taille de la fenêtre
    scale_images()

    while running:
        # Gérer les événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.VIDEORESIZE:
                # Mettre à jour la taille de la fenêtre
                SCREEN_WIDTH, SCREEN_HEIGHT = event.w, event.h
                screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
                scale_images()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:  # Option 1: Attaquer
                    combat_message = f"{dracaufeu.get_nom()} attaque !"
                    combat_phase = 1

        # Remplir l'écran de blanc
        screen.fill(WHITE)

        # Afficher l'arrière-plan
        screen.blit(background_img, (0, 0))

        # Afficher les Pokémon (joueur en bas à gauche, ennemi en haut à droite)
        player_pokemon_x = 50
        player_pokemon_y = SCREEN_HEIGHT - player_pokemon_img.get_height() - 50
        enemy_pokemon_x = SCREEN_WIDTH - enemy_pokemon_img.get_width() - 50
        enemy_pokemon_y = 50

        screen.blit(player_pokemon_img, (player_pokemon_x, player_pokemon_y))  # Joueur
        screen.blit(enemy_pokemon_img, (enemy_pokemon_x, enemy_pokemon_y))  # Ennemi

        # Afficher les infos des Pokémon
        draw_pokemon_info(dracaufeu, player_pokemon_x, player_pokemon_y - 40)  # Infos du Pokémon joueur
        draw_pokemon_info(flamiaou, enemy_pokemon_x, enemy_pokemon_y + enemy_pokemon_img.get_height())  # Infos du Pokémon ennemi

        # Afficher le menu de combat
        pygame.draw.rect(screen, BLACK, (50, SCREEN_HEIGHT - 100, SCREEN_WIDTH - 100, 80), 0)  # Zone du menu de combat
        combat_option = font.render("1. Attaquer", True, WHITE)
        screen.blit(combat_option, (60, SCREEN_HEIGHT - 80))

        # Afficher le message de combat (si applicable)
        if combat_message:
            display_message(combat_message, 60, SCREEN_HEIGHT - 120)

        # Logique de combat
        if combat_phase == 1:
            flamiaou.change_pv(flamiaou.get_pv() - 10)  # Attaque simple
            combat_message = f"{flamiaou.get_nom()} perd 10 PV !"
            combat_phase = 0  # Reset pour attendre une nouvelle action

        # Mettre à jour l'écran
        pygame.display.flip()

        # Limiter la vitesse de la boucle à 30 FPS
        clock.tick(30)

    pygame.quit()

# Lancer le programme
if __name__ == "__main__":
    main()
