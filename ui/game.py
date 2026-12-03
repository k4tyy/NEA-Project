import sys
import time
import pygame
#from ui.select_level import difficulty_level
from ui.map import Map
#from ui.tile import Tile

#paused tab creation
def pause_game():
    pause_tab = pygame.Rect((screen.get_width() - 700) // 2, (screen.get_height() - 620) // 2, 700, 620)
    pygame.draw.rect(screen, "white", pause_tab)

#game function to run the game
def game(my_difficulty_level):
    global screen
    screen = pygame.display.set_mode((1000,900))

    pygame.display.set_caption("Pac-Man")

    screen.fill((34,34, 77))

    current_score = 0
    high_score = 0
    lives = 3

    small_font = pygame.font.Font("assets/fonts/PixelOperatorMono8-Bold.ttf", 25)
    big_font = pygame.font.Font("assets/fonts/PixelOperatorMono8-Bold.ttf", 75)

    
    current_score_text = small_font.render(f"CURRENT SCORE: {current_score}", True, "white")
    screen.blit(current_score_text, (0, 5))

    high_score_text = small_font.render(f"HIGH SCORE: {high_score}", True, "white")
    screen.blit(high_score_text, (660, 5))

    #heart png loads and coordinates
    heart1 = pygame.image.load("assets/pngs/red_heart.png").convert_alpha()
    heart1 = pygame.transform.scale(heart1, (heart1.get_width() * 2.5, heart1.get_height() * 2.5))

    heart2 = pygame.image.load("assets/pngs/red_heart.png").convert_alpha()
    heart2 = pygame.transform.scale(heart2, (heart2.get_width() * 2.5, heart2.get_height() * 2.5))

    heart3 = pygame.image.load("assets/pngs/red_heart.png").convert_alpha()
    heart3 = pygame.transform.scale(heart3, (heart3.get_width() * 2.5, heart3.get_height() * 2.5))

    #change hearts based on lives and game over text
    if lives == 2:
        heart3 = pygame.image.load("assets/pngs/grey_heart.png").convert_alpha()
        heart3 = pygame.transform.scale(heart3, (heart3.get_width() * 2.5, heart3.get_height() * 2.5))
    elif lives == 1:
        heart2 = pygame.image.load("assets/pngs/grey_heart.png").convert_alpha()
        heart2 = pygame.transform.scale(heart2, (heart2.get_width() * 2.5, heart2.get_height() * 2.5))
    elif lives == 0:
        heart1 = pygame.image.load("assets/pngs/grey_heart.png").convert_alpha()
        heart1 = pygame.transform.scale(heart1, (heart1.get_width() * 2.5, heart1.get_height() * 2.5))

        game_over_text: pygame.Surface = big_font.render("GAME OVER", True, (191, 27, 27))
        screen.blit(game_over_text, ((screen.get_width() - game_over_text.get_width()) // 2, (screen.get_height() - game_over_text.get_height())//2))
            
    #display hearts
    screen.blit(heart1, (10, 800))
    screen.blit(heart2, (90, 800))
    screen.blit(heart3, (170, 800))

    #draw map
    myMap = Map()
    myMap.render(screen)

    #update screen
    pygame.display.flip()


    # for i in range(0, 5):

    #     myMap.player.move_right(screen)
    #     myMap.player.render(screen)

    #     pygame.display.flip()

    #     time.sleep(0.5)

    running = True

    #player travel directions based on WASD keys

    #game event loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            #player travel directions based on WASD keys
            if event.type == pygame.KEYDOWN: #checks for keys being pressed
                if event.key == pygame.K_a:
                    myMap.player.move_left(screen)
                if event.key == pygame.K_d:
                    myMap.player.move_right(screen)
                if event.key == pygame.K_w:
                    myMap.player.move_up(screen)
                if event.key == pygame.K_s:
                    myMap.player.move_down(screen)
            # if event.type == pygame.KEYUP: #checks for keys being released
            #     if event.key == pygame.K_a:
            #         moving_left = False
            #     if event.key == pygame.K_d:
            #         moving_right = False
            #     if event.key == pygame.K_w:
            #         moving_up = False
            #     if event.key == pygame.K_s:
            #         moving_down = False
    pygame.quit()