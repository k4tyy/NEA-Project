import pygame
from ui.map import DirEnum
from ui.map import Map

from collections import deque

class Bfs:
    def __init__(self, myMap: Map):
        #initialise array grid for map
        self.grid = [[0 for _ in range(Map.WIDTH)] for _ in range(Map.HEIGHT)]

        #loops to set up grid from the map
        for y in range(Map.HEIGHT):
            for x in range(Map.WIDTH):
                if type(myMap.tiles[x][y].feature) is Map.Tile.NoFeature:
                    self.grid[x][y] = 1

    def solve(self, start, end):
        pass