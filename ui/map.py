import pygame
from enum import Enum, auto
import random

from collections import deque

class Score:

    def __init__(self):
        self.current_score = 0
        self.high_score = 0
        
         #fonts
        self.small_font = pygame.font.Font("assets/fonts/PixelOperatorMono8-Bold.ttf", 25)

    def add(self, to_add: int):
        self.current_score += to_add
        self.render()

    def render(self):
        screen = pygame.display.get_surface()

        #display scores
        current_score_text = self.small_font.render(f"CURRENT SCORE: {self.current_score}", 
                                                    True, "white", Map.BACKGROUND_COLOUR)
        screen.blit(current_score_text, (0, 5))
        
        high_score_text = self.small_font.render(f"HIGH SCORE: {self.high_score}",
                                                  True, "white", Map.BACKGROUND_COLOUR)
        screen.blit(high_score_text, (660, 5))


class DirEnum(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()

class Map:
    WIDTH = 17
    HEIGHT = 17

    BACKGROUND_COLOUR = (34, 34, 77)

        
    ###################################################################################
    #tile class - subclass of Map
    ###################################################################################
    class Tile:
        #set size of tile
        HEIGHT = 30
        WIDTH = 30

        LINE_WIDTH = 5

        ###################################################################################
        #feature classes
        
        #all of these have render and step_on methods.
        ###################################################################################
        class NoFeature:
            def __init__(self, tile: Map.Tile):
                self.position = tile

            def render(self):
                #do nothing
                pass

            def step_on(self):
                pass

        class Pellet:
            COLOUR = (245, 223, 27)

            def __init__(self, tile: Map.Tile):
                self.position = tile
                self.has_pellet = True

            def render(self):
                screen = pygame.display.get_surface()

                #draw pellet
                if self.has_pellet:
                    pygame.draw.circle(screen, Map.Tile.Pellet.COLOUR, self.position.center(), 2)

            def step_on(self):
                if self.has_pellet:
                    self.has_pellet = False

                    self.position.myMap.score.add(10)

        class Power_up_pellet:
            COLOUR = (245, 223, 27)

            def __init__(self, tile: Map.Tile):
                self.position = tile
                self.has_power_up_pellet = True

            def render(self):
                screen = pygame.display.get_surface()

                #draw power up pellet
                if self.has_power_up_pellet:
                    pygame.draw.circle(screen, Map.Tile.Pellet.COLOUR, self.position.center(), 6)

            def step_on(self):
                if self.has_power_up_pellet:
                    self.has_power_up_pellet = False

                    #TODO:
                    #slow down ghosts
                    #can eat ghosts which respawn in the centre, giving points (200, 400, 800, 1600)
                    #get more points from a pellet (50)
                    #ghosts flash white
                    #duration changes by level (6, 5, 4, 3, 2, 1)

        def __init__(self, x: int, y:int, map: Map):
            self.x = x
            self.y = y
            self.myMap = map

            self.has_top = False
            self.has_bottom = False
            self.has_left = False
            self.has_right = False

        #functions to return screen coordinates of tile
        def left(self) -> int:
            return self.x * Map.Tile.WIDTH + self.myMap.offset_x

        def right(self) -> int:
            return self.left() + Map.Tile.WIDTH

        def top(self) -> int:
            return self.y * Map.Tile.HEIGHT + self.myMap.offset_y

        def bottom(self) -> int:
            return self.top() + Map.Tile.HEIGHT
        

        #functions to return corners of tile
        def top_left(self) -> tuple[int, int]:
            return self.left(), self.top()

        def top_right(self) -> tuple[int, int]:
            return self.right(), self.top()

        def bottom_left(self) -> tuple[int, int]:
            return self.left(), self.bottom()

        def bottom_right(self) -> tuple[int, int]:
            return self.right(), self.bottom()
        

        #coordinates for drawing walls of each tile
        def top_left_line_coord(self) -> tuple[int, int]:
            return self.left() + Map.Tile.LINE_WIDTH // 2, self.top() + Map.Tile.LINE_WIDTH // 2

        def top_right_line_coord(self) -> tuple[int, int]:
            return self.right() - Map.Tile.LINE_WIDTH // 2, self.top() + Map.Tile.LINE_WIDTH // 2

        def bottom_left_line_coord(self) -> tuple[int, int]:
            return self.left() + Map.Tile.LINE_WIDTH // 2, self.bottom() - Map.Tile.LINE_WIDTH // 2

        def bottom_right_line_coord(self) -> tuple[int, int]:
            return self.right() - Map.Tile.LINE_WIDTH // 2, self.bottom() - Map.Tile.LINE_WIDTH // 2


        #center of each tile
        def center(self) -> tuple[int, int]:
            return self.left() + Map.Tile.WIDTH // 2, self.top() + Map.Tile.HEIGHT // 2

         #check for clear path
        def can_move(self, direction: DirEnum):
            if direction == DirEnum.LEFT:
                return not self.has_left
            
            if direction == DirEnum.RIGHT:
                return not self.has_right

            if direction == DirEnum.UP:
                return not self.has_top

            if direction == DirEnum.DOWN:
                return not self.has_bottom

            #Should never reach here
            NotImplemented

        #adjacent tile functions
        def next_tile(self, direction: DirEnum) -> Map.Tile:
            if direction == DirEnum.LEFT:
                if self.x > 0:
                    return self.myMap.tiles[self.x - 1][self.y]
                else:
                    return self.myMap.tiles[Map.WIDTH - 1][self.y]

            if direction == DirEnum.RIGHT:
                if self.x < Map.WIDTH - 1:
                    return self.myMap.tiles[self.x + 1][self.y]
                else:
                    return self.myMap.tiles[0][self.y]

            if direction == DirEnum.UP:
                if self.y > 0:
                    return self.myMap.tiles[self.x][self.y - 1]
                else:
                    return self

            if direction == DirEnum.DOWN:
                if self.y < (Map.HEIGHT - 1):
                    return self.myMap.tiles[self.x][self.y + 1]
                else:
                    return self

            #If direction is none of the above, stop.
            NotImplemented

        #render map function
        def render(self):
            screen = pygame.display.get_surface()

            #line set up
            line_colour = (66, 68, 129)

            top_line_colour = (0, 0, 0)
            bottom_line_colour = (25, 125, 26)
            left_line_colour = (50, 80, 200)
            right_line_colour = (200, 30, 60)

            bg = pygame.Rect(self.left(), self.top(), Map.Tile.WIDTH, Map.Tile.HEIGHT)
            pygame.draw.rect(screen, Map.BACKGROUND_COLOUR, bg)

            #draw walls
            if self.has_top:
                pygame.draw.line(
                    screen, top_line_colour, self.top_left_line_coord(),
                    self.top_right_line_coord(), Map.Tile.LINE_WIDTH
                )

            if self.has_bottom:
                pygame.draw.line(
                    screen, bottom_line_colour, self.bottom_left_line_coord(),
                    self.bottom_right_line_coord(), Map.Tile.LINE_WIDTH
                )

            if self.has_left:
                pygame.draw.line(
                    screen, left_line_colour, self.top_left_line_coord(),
                    self.bottom_left_line_coord(), Map.Tile.LINE_WIDTH
                )

            if self.has_right:
                pygame.draw.line(
                    screen, right_line_colour, self.top_right_line_coord(),
                    self.bottom_right_line_coord(), Map.Tile.LINE_WIDTH
                )

            self.feature.render()

    ###################################################################################
    #end of Tile class
    ###################################################################################

    #Player class
    class Player:
        def __init__(self, start: Map.Tile):
            self.position = start

        #display player image
        def render(self, direction: DirEnum):
            screen = pygame.display.get_surface()

            img_player = pygame.image.load("assets/pngs/rocket.png")
            img_player = pygame.transform.scale(img_player, (img_player.get_width() * 0.4, img_player.get_height() * 0.5))

            if direction == DirEnum.UP:
                pass
            elif direction == DirEnum.DOWN:
                img_player = pygame.transform.rotate(img_player, 180)
            elif direction == DirEnum.LEFT:
                img_player = pygame.transform.rotate(img_player, 90)
            elif direction == DirEnum.RIGHT:
                img_player = pygame.transform.rotate(img_player, 270)

            screen.blit(img_player, 
                        (self.position.left() + (Map.Tile.WIDTH - img_player.get_width())//2,
                          self.position.top() + (Map.Tile.HEIGHT - img_player.get_height())//2))

        #movement function
        def move(self, direction: DirEnum):
            if not self.position.can_move(direction):
                return
            
            old_position = self.position
             
            #TODO: Code to make it slide

            self.position = old_position.next_tile(direction) 
            old_position.render()

            self.position.feature.step_on()

            self.render(direction)

            pygame.display.flip()

    class Enemy:
        def __init__(self, img_name: str, start: Map.Tile):
            self.position = start
            img = pygame.image.load(f"assets/pngs/{img_name}.png")
            self.img = pygame.transform.scale(img, (img.get_width() * 0.4, img.get_height() * 0.5))

            self.TICK_ENEMY_HEARTBEAT = pygame.event.custom_type()
            tick_event = pygame.event.Event(self.TICK_ENEMY_HEARTBEAT, {"enemy": self})
            pygame.time.set_timer(tick_event, 200)

        def heart_beat(self):
            #random_value = random.choice(list(DirEnum))

            number = random.randint(1, 10)

            if number < 8:
                return

            myMap = self.position.myMap

            #way_to_go = myMap.myDfs.work_out_direction(self.position, myMap.player.position)
            way_to_go = self.work_out_direction()

            if way_to_go is None:
                pass
            else:   
                self.move(way_to_go)

        #movement function
        def move(self, direction: DirEnum):
            if not self.position.can_move(direction):
                return
            
            old_position = self.position
                
            #TODO: Code to make it slide

            self.position = old_position.next_tile(direction) 
            old_position.render()

            self.render()

            pygame.display.flip()

        def route_to_player(self):
            start = self.position

            myMap = self.position.myMap
            player = myMap.player
            end = player.position

            #rows, cols = Map.HEIGHT, Map.WIDTH
    
            queue = deque([(start, [start])])
            visited = {start}
    
            directions = list(DirEnum)
    
            while queue:
                tile, path = queue.popleft()
    
                if tile == end:
                    return path
    
                for i in directions:
                    
                    if tile.can_move(i):
                        next_tile = tile.next_tile(i)
                        if next_tile not in visited:
                            visited.add(next_tile)
                            queue.append((next_tile, path + [next_tile]))
    
            return None
           
        def work_out_direction(self) -> DirEnum:
            route = self.route_to_player()
    
            if len(route) == 1:
                return None
    
            tile = route[1]

            myPosition = self.position
    
            if tile == myPosition.next_tile(DirEnum.UP):
                return DirEnum.UP
    
            if tile == myPosition.next_tile(DirEnum.DOWN):
                return DirEnum.DOWN
            
            if tile == myPosition.next_tile(DirEnum.LEFT):
                return DirEnum.LEFT
    
            if tile == myPosition.next_tile(DirEnum.RIGHT):
                return DirEnum.RIGHT
    
            #Bomb out
            NotImplementedError

        #display player image
        def render(self):
            screen = pygame.display.get_surface()

            screen.blit(self.img, 
                        (self.position.left() + (Map.Tile.WIDTH - self.img.get_width())//2,
                        self.position.top() + (Map.Tile.HEIGHT - self.img.get_height())//2))

    #create actual map       
    def __init__(self, score: Score):
        self.score = score

        self.tiles = [[Map.Tile(x, y, self) for y in range(Map.HEIGHT)] for x in range(Map.WIDTH)] 

        #entire map block
        self.create_block(0, 0, Map.WIDTH, Map.HEIGHT, Map.Tile.Pellet)

        #create boxes in order of rows starting from top left
        #row 0
        self.create_block(8, 0, 1, 2, Map.Tile.NoFeature)
        
        #row 1
        self.create_block(1, 1, 2, 1, Map.Tile.NoFeature)
        self.create_block(4, 1, 3, 1, Map.Tile.NoFeature)
        self.create_block(10, 1, 3, 1, Map.Tile.NoFeature)
        self.create_block(14, 1, 2, 1, Map.Tile.NoFeature)

        #row 3
        self.create_block(1, 3, 2, 1, Map.Tile.NoFeature)
        self.create_block(4, 3, 1, 4, Map.Tile.NoFeature)
        self.create_block(6, 3, 5, 1, Map.Tile.NoFeature)
        self.create_block(8, 3, 1, 3, Map.Tile.NoFeature)
        self.set_top_only(8, 3)
        self.create_block(12, 3, 1, 4, Map.Tile.NoFeature)
        self.create_block(14, 3, 2, 1, Map.Tile.NoFeature)

        #row 5
        self.create_block(0, 5, 3, 2, Map.Tile.NoFeature)
        self.create_block(4, 5, 3, 1, Map.Tile.NoFeature)
        self.set_left_only(4, 5)
        self.create_block(10, 5, 3, 1, Map.Tile.NoFeature)
        self.create_block(14, 5, 3, 2, Map.Tile.NoFeature)
        self.set_right_only(12, 5)

        #row 8       
        self.create_block(0, 8, 3, 2, Map.Tile.NoFeature)
        self.create_block(4, 8, 1, 2, Map.Tile.NoFeature)
        self.create_block(12, 8, 1, 2, Map.Tile.NoFeature)
        self.create_block(14, 8, 3, 2, Map.Tile.NoFeature)

        #row 9
        self.create_block(6, 9, 5, 1, Map.Tile.NoFeature)
        self.create_block(8, 9, 1, 3, Map.Tile.NoFeature)
        self.set_top_only(8, 9)

        #row 11
        self.create_block(1, 11, 2, 1, Map.Tile.NoFeature)
        self.create_block(4, 11, 3, 1, Map.Tile.NoFeature)
        self.create_block(10, 11, 3, 1, Map.Tile.NoFeature)
        self.create_block(14, 11, 2, 1, Map.Tile.NoFeature)
        self.create_block(2, 11, 1, 3, Map.Tile.NoFeature)
        self.create_block(14, 11, 1, 3, Map.Tile.NoFeature)
        self.set_top_and_right_only(2, 11)
        self.set_top_and_left_only(14, 11)

        #row 13
        self.create_block(0, 13, 1, 1, Map.Tile.NoFeature)
        self.create_block(4, 13, 1, 3, Map.Tile.NoFeature)
        self.create_block(6, 13, 5, 1, Map.Tile.NoFeature)
        self.create_block(12, 13, 1, 3, Map.Tile.NoFeature)
        self.create_block(16, 13, 1, 1, Map.Tile.NoFeature)
        self.create_block(8, 13, 1, 3, Map.Tile.NoFeature)
        self.set_top_only(8, 13)

        #row 15
        self.create_block(1, 15, 6, 1, Map.Tile.NoFeature)
        self.create_block(10, 15, 6, 1, Map.Tile.NoFeature)
        self.set_bottom_only(4, 15)
        self.set_bottom_only(12, 15)

        #clear tunnel walls
        self.tiles[0][7].has_left = False
        self.tiles[Map.WIDTH - 1][7].has_right = False

        self.tiles[0][1].feature = Map.Tile.NoFeature(self.tiles[0][1])
        self.tiles[0][1].feature = Map.Tile.Power_up_pellet(self.tiles[0][1])

        self.tiles[16][1].feature = Map.Tile.NoFeature(self.tiles[16][1])
        self.tiles[16][1].feature = Map.Tile.Power_up_pellet(self.tiles[16][1])

        self.tiles[0][12].feature = Map.Tile.NoFeature(self.tiles[0][12])
        self.tiles[0][12].feature = Map.Tile.Power_up_pellet(self.tiles[0][12])

        self.tiles[16][12].feature = Map.Tile.NoFeature(self.tiles[16][12])
        self.tiles[16][12].feature = Map.Tile.Power_up_pellet(self.tiles[16][12])

        # self.tiles[16][1].Map.Tile.NoFeature
        # self.tiles[16][1].Map.Tile.Power_up_pellet

        # self.tiles[0][12].Map.Tile.NoFeature
        # self.tiles[0][12].Map.Tile.Power_up_pellet

        # self.tiles[16][12].Map.Tile.NoFeature
        # self.tiles[16][12].Map.Tile.Power_up_pellet

        #loop through each tile in grid
        for y in range(Map.HEIGHT):
            for x in range(Map.WIDTH):
                this_tile = self.tiles[x][y]

                #draw wall if tile has a wall
                if this_tile.has_top and y > 0:
                    this_tile.next_tile(DirEnum.UP).has_bottom = True
                if this_tile.has_bottom and y < Map.HEIGHT - 1:
                    this_tile.next_tile(DirEnum.DOWN).has_top = True
                if this_tile.has_left:
                    this_tile.next_tile(DirEnum.LEFT).has_right = True
                if this_tile.has_right:
                    this_tile.next_tile(DirEnum.RIGHT).has_left = True
        
        #draw player at set coordinate
        self.player = Map.Player(self.tiles[8][12])

        #create enemies
        self.enemy1 = Map.Enemy("orange_alien", self.tiles[6][7])
        self.enemy2 = Map.Enemy("pink_alien", self.tiles[7][7])
        self.enemy3 = Map.Enemy("redish_alien", self.tiles[8][7])
        self.enemy4 = Map.Enemy("ufo", self.tiles[9][7])

    #calculate map size
    def map_width(self):
        return Map.WIDTH * Map.Tile.WIDTH

    def map_height(self):
        return Map.HEIGHT * Map.Tile.HEIGHT


    #function to add box
    def create_block(self, top_left_x: int, top_left_y: int, block_width: int, block_height: int, feature_cls):
        for x in range(top_left_x, top_left_x + block_width):
            self.tiles[x][top_left_y].has_top = True
            self.tiles[x][top_left_y + block_height - 1].has_bottom = True

        for y in range(top_left_y, top_left_y + block_height):
            self.tiles[top_left_x][y].has_left = True
            self.tiles[top_left_x + block_width - 1][y].has_right = True

        for y in range(top_left_y, top_left_y + block_height):
            for x in range(top_left_x, top_left_x + block_width):
                self.tiles[x][y].feature = feature_cls(self.tiles[x][y])


    #functions to remove uncesessary lines
    #top line only
    def set_top_only(self, top_left_x, top_left_y):
        self.tiles[top_left_x][top_left_y].has_left = False
        self.tiles[top_left_x][top_left_y].has_right = False
        self.tiles[top_left_x][top_left_y].has_bottom = False

    #left line only
    def set_left_only(self, top_left_x, top_left_y):
        self.tiles[top_left_x][top_left_y].has_top = False
        self.tiles[top_left_x][top_left_y].has_right = False
        self.tiles[top_left_x][top_left_y].has_bottom = False

    #right line only
    def set_right_only(self, top_left_x, top_left_y):
        self.tiles[top_left_x][top_left_y].has_left = False
        self.tiles[top_left_x][top_left_y].has_top = False
        self.tiles[top_left_x][top_left_y].has_bottom = False

    #bottom line only
    def set_bottom_only(self, top_left_x, top_left_y):
        self.tiles[top_left_x][top_left_y].has_left = False
        self.tiles[top_left_x][top_left_y].has_right = False
        self.tiles[top_left_x][top_left_y].has_top = False

    #top and right line only
    def set_top_and_right_only(self, top_left_x: int, top_left_y):
        self.tiles[top_left_x][top_left_y].has_left = False
        self.tiles[top_left_x][top_left_y].has_bottom = False

    #top and left line only
    def set_top_and_left_only(self, top_left_x, top_left_y):
        self.tiles[top_left_x][top_left_y].has_right = False
        self.tiles[top_left_x][top_left_y].has_bottom = False

    #function to draw map
    def render(self):
        # #line set up
        # line_colour = (66, 68, 129)
        # pellet_colour = (66, 168, 129)
        # line_width = 5

        screen = pygame.display.get_surface()

        self.offset_x = (screen.get_width() - self.map_width())/2
        self.offset_y = (screen.get_height() - self.map_height())/2

        #loops to run through each tile of the map
        for y in range(Map.HEIGHT):
            for x in range(Map.WIDTH):
                this_tile = self.tiles[x][y]
                this_tile.render()

        self.player.render(DirEnum.UP)

    def count_pellets(self) -> int:
        no_of_pellets = 0
        #loops to run through each tile of the map
        for y in range(Map.HEIGHT):
            for x in range(Map.WIDTH):
                this_tile = self.tiles[x][y]
                feature = this_tile.feature
                if type(this_tile.feature) is Map.Tile.Pellet:
                    feature = this_tile.feature
                    if feature.has_pellet:
                        no_of_pellets += 1

        return no_of_pellets

    def stop_heart_beat(self):
        pygame.time.set_timer(self.enemy1.TICK_ENEMY_HEARTBEAT, 0)
        pygame.time.set_timer(self.enemy2.TICK_ENEMY_HEARTBEAT, 0)
        pygame.time.set_timer(self.enemy3.TICK_ENEMY_HEARTBEAT, 0)
        pygame.time.set_timer(self.enemy4.TICK_ENEMY_HEARTBEAT, 0)
        