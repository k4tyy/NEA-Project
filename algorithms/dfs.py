import pygame
from ui.map import Map

class Dfs:
    def __init__(self):
        #initialise array grid for map
        map_array = [[0] * Map.self.width] * Map.self.heights
        
    def check_is_goal_reached(self, current_node, goal_node):
        if current_node == goal_node:
            return True
        
    while not check_is_goal_reached():
        movement_array = [Map.can_move_left(), Map.can_move_right(), Map.can_move_up(), Map.can_move_down()]
        pass
        #tbc