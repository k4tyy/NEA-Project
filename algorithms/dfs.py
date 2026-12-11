import pygame
from ui.map import DirEnum
from ui.map import Map

from collections import deque

class Dfs:
    def __init__(self, myMap: Map):
        #initialise array grid for map
        self.grid = [[0 for _ in range(Map.WIDTH)] for _ in range(Map.HEIGHT)]

        #loops to set up grid from the map
        for y in range(Map.HEIGHT):
            for x in range(Map.WIDTH):
                if type(myMap.tiles[x][y].feature) is Map.Tile.NoFeature:
                    self.grid[x][y] = 1

    def solve_maze(self, start, end):
        rows, cols = len(self.grid), len(self.grid[0])

        queue = deque([(start, [start])])
        visited = {start}

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            (r, c), path = queue.popleft()

            if (r, c) == end:
                return path

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and 0 <= nc < cols and 
                    self.grid[nr][nc] == 0 and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    queue.append(((nr, nc), path + [(nr, nc)]))

        return None

    def work_out_direction(self, start: Map.Tile, end: Map.Tile) -> DirEnum:
        route = self.solve_maze((start.x, start.y), 
                                (end.x, end.y))

        (nx, ny) = route[1]

        if nx == start.x and ny == start.y - 1:
            return DirEnum.UP

        if nx == start.x and ny == start.y + 1:
            return DirEnum.DOWN
        
        if nx == start.x - 1 and ny == start.y:
            return DirEnum.LEFT

        if nx == start.x + 1 and ny == start.y:
            return DirEnum.RIGHT

        #Bomb out
        NotImplementedError
    


    # def check_is_goal_reached(self, current_node: Map.Tile, goal_node: Map.Tile):
    #     if current_node == goal_node:
    #         return True

    # def mark_tile_visited(self, position: Map.Tile):
    #     if not any(movement_array):
    #         position.Map.Tile.visited = True
        

    # def explore_routes(self, route: list, goal_node: Map.Tile):
    #     while not self.check_is_goal_reached(self.position, goal_node):
    #         current_route_length = len(self.route) #count length of current route
    #         movement_array = []

    #         if self.position.can_move(DirEnum.LEFT):
    #             movement_array.append(DirEnum.LEFT)
    #         if self.position.can_move(DirEnum.RIGHT):
    #             movement_array.append(DirEnum.RIGHT)
    #         if self.position.can_move(DirEnum.UP):
    #             movement_array.append(DirEnum.UP)
    #         if self.position.can_move(DirEnum.DOWN):
    #             movement_array.append(DirEnum.DOWN) 
            
    #         original_position = self.position
    #         current_position = self.position
    #         while any(movement_array): #if can move in any direction
    #             for neighbour in movement_array: #go in each direction and add to route
    #                 Map.move(DirEnum[neighbour])
    #                 self.routed.append(self.position)


    #         return None


    #     return current_route_length 
