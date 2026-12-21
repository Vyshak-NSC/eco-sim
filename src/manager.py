from src.entities.link import Link

class Manager:
    def __init__(self, world):
        self.world = world
        self.entities = {}
        self.next_entity_id = 1
        self.current_tick = 0
    
    def register_entity(self, entity):
        if entity.id is not None: 
            return False
        position = self.world.nearest_free_cell(entity.x, entity.y)
        
        if position is None:
            return False
        x,y = position
        
        entity.x = x
        entity.y = y
        entity.set_id(self.next_entity_id)
        
        entity._attach_link(Link(manager=self, entity_id=entity.id))
        
        self.world.set_occupant(x,y, entity.id)
        self.entities[entity.id] = entity
        self.next_entity_id += 1
        
        return True

    def tick(self):
        self.current_tick += 1
        
        for entity in self.entities.values():
            if not entity.is_alive():
                continue
            # entity.
                
        self.world.regenerate()