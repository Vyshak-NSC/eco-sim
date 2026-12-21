from src.world_config.nutrient import Nutrient

class Entity:
    MAX_ENERGY = 100
    MAX_HEALTH = 100

    def __init__(self, x, y, energy=MAX_ENERGY, health=MAX_HEALTH):
        self.id     = None
        self._link  = None
        self.energy =  energy
        self.health = health
        
        self.x = x
        self.y = y
        
        self.BASE_METABOLISM = 0.5
        
        self.traits = {}
        
        self.nutrient_bank = {Nutrient.FUEL : 0, Nutrient.MINERAL : 0}
    
    def set_id(self, id):
        self.id = id
    
    @property
    def link(self):
        return self._link
    
    def _attach_link(self, link):
        if self._link is not None:
            raise ValueError("Entity already has a Link")
        self._link = link
    
    def is_alive(self):
        return self.health > 0
    
    def apply_energy_cost(self, action):
        if self.health <= 0:
            return
        
        cost = self.BASE_METABOLISM + self.action_costs[action]
        self.energy = max(0, self.energy - cost) 
        if self.energy == 0:
            self.health -= 2
    
    
    def add_trait(self, trait):
        if trait.trait_id in self.traits:
            return False
        
        self.traits[trait.trait_id] = trait
        trait.on_acquired(self)
        
        return True
    
    def get_trait(self, trait_id):
        trait = self.traits.get(trait_id)
        
        if trait is None or not trait.active:
            return False

        return trait
    
    def remove_trait(self, trait_id):
        trait = self.traits.pop(trait_id,None)
        if trait is None:
            return False
        trait.on_removed(self)
        return True
    
    def has_trait(self, trait_id):
        return self.get_trait(trait_id) is not None