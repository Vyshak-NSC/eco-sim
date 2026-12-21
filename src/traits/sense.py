from src.traits.trait import Trait

class Sense(Trait):

    @property
    def trait_id(self):
        return "sense"

    def sense(self):
        ...