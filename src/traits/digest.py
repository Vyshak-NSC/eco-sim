from src.traits.trait import Trait

class Digest(Trait):

    @property
    def trait_id(self):
        return "digest"

    def digest(self, entity, nutrient, amount):
        if not self.active:
            return 0

        # Digestion-specific logic 