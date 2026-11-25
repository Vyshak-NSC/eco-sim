from src.traits.trait import Trait

class Absorption(Trait):

    @property
    def trait_id(self):
        return "absorption"

    def absorb(self, entity, nutrient, amount):
        if not self.active:
            return 0

        # Absorption-specific logic