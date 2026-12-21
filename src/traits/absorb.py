from src.traits.trait import Trait

class Absorb(Trait):

    @property
    def trait_id(self):
        return "absorb"

    def absorb(self, entity, nutrient, amount):
        if not self.active:
            return 0