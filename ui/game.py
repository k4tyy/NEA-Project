import sys
from algorithms.dfs import Dfs
import pygame
from ui.map import Map
from ui.map import Score
from ui.map import DirEnum
# from ui.map import Pellet

#paused tab creation
def pause_game():
    pause_tab = pygame.Rect((screen.get_width() - 700) // 2, (screen.get_height() - 620) // 2, 700, 620)
    pygame.draw.rect(screen, "white", pause_tab)
    # TODO

#game function to run the game
def game(my_difficulty_level):
    global screen
    screen = pygame.display.set_mode((1000,900))

    pygame.display.set_caption("Pac-Man")

    screen.fill((34,34, 77))

    #set game stats
    
    lives = 3

    #fonts
    big_font = pygame.font.Font("assets/fonts/PixelOperatorMono8-Bold.ttf", 75)

   
    #heart png loads and coordinates
    heart1 = pygame.image.load("assets/pngs/red_heart.png").convert_alpha()
    heart1 = pygame.transform.scale(heart1, (heart1.get_width() * 2.5, heart1.get_height() * 2.5))

    heart2 = pygame.image.load("assets/pngs/red_heart.png").convert_alpha()
    heart2 = pygame.transform.scale(heart2, (heart2.get_width() * 2.5, heart2.get_height() * 2.5))

    heart3 = pygame.image.load("assets/pngs/red_heart.png").convert_alpha()
    heart3 = pygame.transform.scale(heart3, (heart3.get_width() * 2.5, heart3.get_height() * 2.5))

    #change hearts based on lives and game over text
    if lives <= 2:
        heart3 = pygame.image.load("assets/pngs/grey_heart.png").convert_alpha()
        heart3 = pygame.transform.scale(heart3, (heart3.get_width() * 2.5, heart3.get_height() * 2.5))
    elif lives <= 1:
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

    score = Score()
    score.render()

    #draw map
    myMap = Map(score)
    myMap.render()
    myMap.enemy1.render()
    myMap.enemy2.render()
    myMap.enemy3.render()
    myMap.enemy4.render()


    #update screen
    pygame.display.flip()

    running = True

    #game event loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

            elif event.type in {
                myMap.enemy1.TICK_ENEMY_HEARTBEAT,
                myMap.enemy2.TICK_ENEMY_HEARTBEAT,
                myMap.enemy3.TICK_ENEMY_HEARTBEAT,
                myMap.enemy4.TICK_ENEMY_HEARTBEAT
            }:
                enemy = event.enemy
                enemy.heart_beat()

            elif event.type == pygame.KEYDOWN: #checks for keys being pressed
                #player travel directions based on WASD keys
                if event.key == pygame.K_a:
                    myMap.player.move(DirEnum.LEFT)
                if event.key == pygame.K_d:
                    myMap.player.move(DirEnum.RIGHT)
                if event.key == pygame.K_w:
                    myMap.player.move(DirEnum.UP)
                if event.key == pygame.K_s:
                    myMap.player.move(DirEnum.DOWN)

                balls = myMap.count_pellets()

                if event.key == pygame.K_k:
                    balls = 0
    
                #count pellets to win
                if balls == 0:
                    myMap.stop_heart_beat()
                    you_win_text: pygame.Surface = big_font.render("YOU WIN", True, (226, 171, 94))
                    screen.blit(you_win_text, ((screen.get_width() - you_win_text.get_width()) // 2, (screen.get_height() - you_win_text.get_height())//2))
                    pygame.display.flip()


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