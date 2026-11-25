from src.entities.actions import Action
from src.world_config.genmap import gen_hotspot, gen_noise, rng, GENERATORS
from src.world_config.nutrient import Nutrients, Nutrient
import numpy as np

class World:
    def __init__(self, size, seed):
        self.size = size
        self.seed = seed
        self.rng = rng(seed)
        
        self.stock = {}
        self.capacity = {}
        
        self.grid = np.zeros((size, size), dtype=np.int32)
        
        for nutrient, param in Nutrients.items():
            r_gen = rng(seed + int(nutrient))
            generator = GENERATORS[param['kind']]

            grid = generator(size, r_gen, param)
            
            self.capacity[nutrient] = grid
            self.stock[nutrient] = grid.astype(np.float64)
    
    def regenerate(self):
        for nutrient, param in Nutrients.items():
            rate = param['regen']

            np.minimum(
                self.capacity[nutrient],
                self.stock[nutrient] + rate,
                out = self.stock[nutrient]
           )
    
    def set_occupant(self, x, y, entity_id):
        self.grid[y][x] = entity_id

    def move_occupant(self, old_x, old_y, new_x, new_y):
        position = self.grid[old_y][old_x]
        self.clear_occupant(old_x, old_y)
        self.grid[new_y][new_x] = position
        
    def clear_occupant(self, x, y):
        self.grid[y][x] = 0
    
    def in_bounds(self, x, y):
        return x >= 0 and x < self.size and y >= 0 and y< self.size
    
    def is_free(self, x, y):
        return self.grid[y][x] == 0
    
    def get_cell_stock(self, x, y):
        state = {}
        for nutrient, value in Nutrients.items():
            state[nutrient.name] = float(self.stock[nutrient][y][x])
        return state
    
    # ========== Helpers ==========
    def random_cell(self):
        free_cells = np.argwhere(self.grid==0)
        
        if len(free_cells) == 0:
            return None
        
        y,x = free_cells[self.rng.integers(len(free_cells))]
        return int(x), int(y)

    def nearest_free_cell(self, x, y, radius=3):
        if not self.in_bounds(x,y): 
            return None
        if self.is_free(x,y):
            return x,y
        
        for rd in range(1,radius+1):
            for dy in range(-rd,rd+1):
                for dx in range(-rd,rd+1):
                    # check only teh outer border
                    if max(abs(dx), abs(dy)) != rd:
                        continue
                    
                    nx = x + dx
                    ny = y + dy
                    
                    if not self.in_bounds(nx, ny): 
                        continue
                    if self.is_free(nx, ny):
                        return nx, ny
                
        return None