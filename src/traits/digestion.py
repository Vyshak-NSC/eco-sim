from src.traits.trait import Trait

class Digestion(Trait):

    @property
    def trait_id(self):
        return "digestion"

    def digest(self, entity, nutrient, amount):
        if not self.active:
            return 0

        # Digestion-specific logic