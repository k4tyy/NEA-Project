import pygame

#from ui.tile import Tile

class Map:
    #set size of tile
    tile_height = 30
    tile_width = 30

    ###################################################################################
    #tile class - subclass of Map
    ###################################################################################
    class Tile:
        line_width = 5

        def __init__(self, x: int, y:int, map: Map):
            self.x = x
            self.y = y
            self.myMap = map

            self.has_top = False
            self.has_bottom = False
            self.has_left = False
            self.has_right = False

            self.has_pellet = True


        #functions to return screen coordinates of tile
        def left(self) -> int:
            return self.x * Map.tile_width + self.myMap.offset_x

        def right(self) -> int:
            return self.left() + Map.tile_width

        def top(self) -> int:
            return self.y * Map.tile_height + self.myMap.offset_y

        def bottom(self) -> int:
            return self.top() + Map.tile_height
        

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
            return self.left() + Map.Tile.line_width // 2, self.top() + Map.Tile.line_width // 2

        def top_right_line_coord(self) -> tuple[int, int]:
            return self.right() - Map.Tile.line_width // 2, self.top() + Map.Tile.line_width // 2

        def bottom_left_line_coord(self) -> tuple[int, int]:
            return self.left() + Map.Tile.line_width // 2, self.bottom() - Map.Tile.line_width // 2

        def bottom_right_line_coord(self) -> tuple[int, int]:
            return self.right() - Map.Tile.line_width // 2, self.bottom() - Map.Tile.line_width // 2


        #center of each tile
        def center(self) -> tuple[int, int]:
            return self.left() + Map.tile_width / 2, self.top() + Map.tile_height / 2


        #adjacent tile functions
        def next_tile_left(self) -> Map.Tile:
            if self.x > 0:
                next_tile = self.myMap.tiles[self.x - 1][self.y]
            else:
                next_tile = self.myMap.tiles[self.myMap.width - 1][self.y]

            return next_tile

        def next_tile_right(self) -> Map.Tile:
            if self.x < self.myMap.width - 1:
                next_tile = self.myMap.tiles[self.x + 1][self.y]
            else:
                next_tile = self.myMap.tiles[0][self.y]

            return next_tile

        def next_tile_up(self) -> Map.Tile:
            if self.y > 0:
                next_tile = self.myMap.tiles[self.x][self.y - 1]
                return next_tile
            else:
                return self

        def next_tile_down(self) -> Map.Tile:
            if self.y < (self.myMap.height - 1):
                next_tile = self.myMap.tiles[self.x][self.y + 1]
                return next_tile
            else:
                return self


        #render map function
        def render(self, screen: pygame.Surface):
            #line set up
            line_colour = (66, 68, 129)

            top_line_colour = (0, 0, 0)
            bottom_line_colour = (25, 125, 26)
            left_line_colour = (50, 80, 200)
            right_line_colour = (200, 30, 60)

            pellet_colour = (66, 168, 129)
            

            bg = pygame.Rect(self.left(), self.top(), Map.tile_width, Map.tile_height)
            pygame.draw.rect(screen, (34, 34, 77), bg)

            #draw walls
            if self.has_top:
                pygame.draw.line(
                    screen, top_line_colour, self.top_left_line_coord(),
                    self.top_right_line_coord(), Map.Tile.line_width
                )

            if self.has_bottom:
                pygame.draw.line(
                    screen, bottom_line_colour, self.bottom_left_line_coord(),
                    self.bottom_right_line_coord(), Map.Tile.line_width
                )

            if self.has_left:
                pygame.draw.line(
                    screen, left_line_colour, self.top_left_line_coord(),
                    self.bottom_left_line_coord(), Map.Tile.line_width
                )

            if self.has_right:
                pygame.draw.line(
                    screen, right_line_colour, self.top_right_line_coord(),
                    self.bottom_right_line_coord(), Map.Tile.line_width
                )

            #draw pellet
            if self.has_pellet:
                pygame.draw.circle(screen, pellet_colour, self.center(), 2)

    ###################################################################################
    #end of Tile class
    ###################################################################################

    #Player class
    class Player:
        def __init__(self, start: Map.Tile, map: Map):
            self.position = start
            self.myMap = map


        #display player image
        def render(self, screen: pygame.Surface, direction):
            img_player = pygame.image.load("assets/pngs/rocket.png")
            img_player = pygame.transform.scale(img_player, (img_player.get_width() * 0.5, img_player.get_height() * 0.5))

            if direction == "up":
                pass
            elif direction == "down":
                img_player = pygame.transform.rotate(img_player, 180)
            elif direction == "left":
                img_player = pygame.transform.rotate(img_player, 90)
            elif direction == "right":
                img_player = pygame.transform.rotate(img_player, 270)

            screen.blit(img_player, 
                        (self.position.left() + (Map.tile_width - img_player.get_width())//2,
                          self.position.top() + (Map.tile_height - img_player.get_width())//2))


        #check for clear path
        def can_move_left(self):
            if self.position.has_left:
                return False

            return True

        def can_move_right(self):
            if self.position.has_right:
                return False

            return True

        def can_move_up(self):
            if self.position.has_top:
                return False

            return True

        def can_move_down(self):
            if self.position.has_bottom:
                return False

            return True


        #movement functions
        def move_left(self, screen: pygame.Surface):
            if not self.can_move_left():
                return
            
            old_position = self.position
             
            #TODO: Code to make it slide

            self.position = old_position.next_tile_left() 

            old_position.render(screen)

            self.render(screen, direction="left")

            pygame.display.flip()

        def move_right(self, screen: pygame.Surface):
            if not self.can_move_right():
                return
            old_position = self.position
             
            #TODO: Code to make it slide

            self.position = old_position.next_tile_right() 

            old_position.render(screen)

            self.render(screen, direction="right")

            pygame.display.flip()

        def move_up(self, screen: pygame.Surface):
            if not self.can_move_up():
                return
            old_position = self.position
             
             #TODO: Code to make it slide

            self.position = old_position.next_tile_up() 

            old_position.render(screen)

            self.render(screen, direction="up")

            pygame.display.flip() 

        def move_down(self, screen: pygame.Surface):
            if not self.can_move_down():
                return
            
            old_position = self.position
             
            #TODO: Code to make it slide

            self.position = old_position.next_tile_down() 

            old_position.render(screen)

            self.render(screen, direction="down")

            pygame.display.flip()


    #create actual map       
    def __init__(self):
        self.width = 17
        self.height = 17

        self.tiles = [[Map.Tile(x, y, self) for y in range(self.height)] for x in range(self.width)] 

        #entire map block
        self.create_block(0,0,self.width,self.height, True)

        #create boxes in order of rows starting from top left
        #row 0
        self.create_block(8, 0, 1, 2)
        
        #row 1
        self.create_block(1, 1, 2, 1)
        self.create_block(4, 1, 3, 1)
        self.create_block(10, 1, 3, 1)
        self.create_block(14, 1, 2, 1)

        #row 3
        self.create_block(1, 3, 2, 1)
        self.create_block(4, 3, 1, 4)
        self.create_block(6, 3, 5, 1)
        self.create_block(8, 3, 1, 3)
        self.set_top_only(8, 3)
        self.create_block(12, 3, 1, 4)
        self.create_block(14, 3, 2, 1)

        #row 5
        self.create_block(0, 5, 3, 2)
        self.create_block(4, 5, 3, 1)
        self.set_left_only(4, 5)
        self.create_block(10, 5, 3, 1)
        self.create_block(14, 5, 3, 2)
        self.set_right_only(12, 5)

        #row 8       
        self.create_block(0, 8, 3, 2)
        self.create_block(4, 8, 1, 2)
        self.create_block(12, 8, 1, 2)
        self.create_block(14, 8, 3, 2)

        #row 9
        self.create_block(6, 9, 5, 1)
        self.create_block(8, 9, 1, 3)
        self.set_top_only(8, 9)

        #row 11
        self.create_block(1, 11, 2, 1)
        self.create_block(4, 11, 3, 1)
        self.create_block(10, 11, 3, 1)
        self.create_block(14, 11, 2, 1)
        self.create_block(2, 11, 1, 3)
        self.create_block(14, 11, 1, 3)
        self.set_top_and_right_only(2, 11)
        self.set_top_and_left_only(14, 11)

        #row 13
        self.create_block(0, 13, 1, 1)
        self.create_block(4, 13, 1, 3)
        self.create_block(6, 13, 5, 1)
        self.create_block(12, 13, 1, 3)
        self.create_block(16, 13, 1, 1)
        self.create_block(8, 13, 1, 3)
        self.set_top_only(8, 13)

        #row 15
        self.create_block(1, 15, 6, 1)
        self.create_block(10, 15, 6, 1)
        self.set_bottom_only(4, 15)
        self.set_bottom_only(12, 15)

        #clear tunnel walls
        self.tiles[0][7].has_left = False
        self.tiles[self.width - 1][7].has_right = False


        #loop through each tile in grid
        for y in range(self.height):
            for x in range(self.width):
                this_tile = self.tiles[x][y]

                #draw wall if tile has a wall
                if this_tile.has_top and y > 0:
                    this_tile.next_tile_up().has_bottom = True
                if this_tile.has_bottom and y < self.height - 1:
                    this_tile.next_tile_down().has_top = True
                if this_tile.has_left:
                    this_tile.next_tile_left().has_right = True
                if this_tile.has_right:
                    this_tile.next_tile_right().has_left = True

        #draw player at set coordinate
        self.player = Map.Player(self.tiles[8][12], self)


    #calculate map size
    def map_width(self):
        return self.width * Map.tile_width

    def map_height(self):
        return self.height * Map.tile_height


    #function to add box
    def create_block(self, top_left_x, top_left_y, block_width, block_height, has_pellet = False):
        for x in range(top_left_x, top_left_x + block_width):
            self.tiles[x][top_left_y].has_top = True
            self.tiles[x][top_left_y + block_height - 1].has_bottom = True

        for y in range(top_left_y, top_left_y + block_height):
            self.tiles[top_left_x][y].has_left = True
            self.tiles[top_left_x + block_width - 1][y].has_right = True

        for y in range(top_left_y, top_left_y + block_height):
            for x in range(top_left_x, top_left_x + block_width):
                self.tiles[x][y].has_pellet = has_pellet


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
    def render(self, screen: pygame.Surface):
        # #line set up
        # line_colour = (66, 68, 129)
        # pellet_colour = (66, 168, 129)
        # line_width = 5

        self.offset_x = (screen.get_width() - self.map_width())/2
        self.offset_y = (screen.get_height() - self.map_height())/2

        #loops to run through each tile of the map
        for y in range(self.height):
            for x in range(self.width):
                this_tile = self.tiles[x][y]
                this_tile.render(screen)

        self.player.render(screen, direction="up")