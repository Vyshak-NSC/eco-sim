# # from src.world_config.world import World
# # from src.world_config.nutrient import Nutrient

# # from src.entities.entity import Entity, Creature
# # from src.entities.actions import Action

# # import numpy as np

# # w = World(10, 1725321)
# # e = Creature(1, 10, 100, 2, 2)
# # print(e.energy, e.health)
# # e.apply_energy_cost(2)

# # print(e.energy, e.health)
# # # for row in w.capacity[Nutrient.FUEL]:
# # #     print(" ".join(f"{value:2d}" for value in row))

# # # print("=======================================")
# # # for row in w.capacity[Nutrient.MINERAL]:
# # #     print(" ".join(f"{value:2d}" for value in row))

# # # for row in w.grid:
# # #     print(" ".join(f"{value:2d}" for value in row))


# # # full_map = np.dstack((w.grid, *w.capacity.values()))
# # # for row in full_map:
# # #     formatted_cells = [f"({a:2d},{b:2d},{c:2d})" for a, b, c in row]
# # #     print("  ".join(formatted_cells))
    

# # # def show():
# # #     nutrient_map = np.dstack(list(w.stock.values()))
# # #     for row in nutrient_map:
# # #         formatted_cells = [f"(F{a:2d},M{b:2d})" for a, b in row]
# # #         print("  ".join(formatted_cells))

# # # show()
# # # print("=============================================")
# # # w.stock[Nutrient.FUEL][9][9] -= 10
# # # show()


# # # w.add_entity()
# # # print(w.get_cell_stock(1,1)['MINERAL'])




# from src.world_config.world import World
# from src.entities.entity import Entity
# from src.manager import Manager
# from src.entities.actions import DIRECTIONS, Action


# # print("Grid shape:", world.grid.shape)
# # print("Grid data type:", world.grid.dtype)

# # print("Random cell:", world.random_cell())

# # world.set_occupant(2, 3, 101)
# # print("After placing entity:", world.grid[3][2])

# # world.clear_occupant(2, 3)
# # print("After clearing cell:", world.grid[3][2])
# world = World(size=5, seed=42)
# manager = Manager(world)
# ent = Entity(1,1)
# world.set_occupant(1,1, 10)
# manager.register_entity(ent)
# print("Entity 1 Id :", ent.id)
# print("Entity 1 Pos: x", ent.x, " y: " , ent.y)
# print("Entity 1 Link:", ent.link)

# ent.link.move(DIRECTIONS[Action.RIGHT])
# print("Entity 1 Pos: x", ent.x, " y: " , ent.y)

# # ent2 = Entity(1,1)
# # manager.register_entity(ent2)
# # print("Entity 2 Id  :", ent2.id)
# # print("Entity 2 Pos : x", ent2.x, " y: " , ent2.y)
# # print("Entity 2 Link:", ent2.link)


# from src.world_config.world import World
# from src.manager import Manager
# from src.entities.entity import Entity

# world = World(size=5, seed=42)
# manager = Manager(world)

# e1 = Entity(1, 0)
# e2 = Entity(1, 1)
# e3 = Entity(1, 2)

# manager.register_entity(e1)
# manager.register_entity(e2)
# manager.register_entity(e3)

# print("Initial grid:")
# print(world.grid)
# manager.tick()
# print("Final")
# print(world.grid)

from src.records.record_manager import RecordManager
from src.entities.entity import Entity

records = RecordManager()
records.load_records()

entity = Entity(5, 5)

for trait_id in ["absorb", "digest", "move", "sense"]:
    trait = records.create_trait(trait_id)
    entity.add_trait(trait)

print(entity.traits)
print(entity.has_trait("absorb"))
print(entity.has_trait("move"))