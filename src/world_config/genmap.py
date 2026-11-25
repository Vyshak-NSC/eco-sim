from random import randrange
import numpy as np


def rng(seed):
    return np.random.default_rng(seed)

def gen_noise(size, rng, p):
    # max cap + (max - min)*random - rando fuel spread 
    return rng.integers(
        p['min'],
        p['max'] + 1,
        (size,size)
    ).astype(np.float64)

def gen_hotspot(size, rng, p):
    # generate random spots
    y,x = np.ogrid[:size, :size]
    
    spots = [
        (rng.integers(size),
         rng.integers(size),
        rng.integers(p['radius'][0], p['radius'][1]+1)
        )
        for _ in range(p['count'])
    ]
    
    
    # manhatten formula siused to maek distance fom spot to obtain a diamond shaped hotspot
    # M = Mmax * max(0, (1-distance/radius))
    # M si teh mineral capacity, Mmax is teh max allowed limit per spot
    # Mineral capacity decreases linearly with distance.
    # distance = abs(current_x - spot_x) + abs(current_y - spot_y)
        
    grid = np.zeros((size, size), dtype=np.float64)
    
    for hx, hy, radius in spots:
        distance = np.abs(x-hx) + np.abs(y-hy)
        nutrient_map = p['max'] * np.maximum(
            0,
            1 - distance/radius
        )
        grid = np.maximum(grid, nutrient_map)
        
    return grid.astype(np.float64)


GENERATORS ={
    "noise"   : gen_noise,
    "hotspot" : gen_hotspot
}
