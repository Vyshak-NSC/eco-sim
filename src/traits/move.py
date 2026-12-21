from src.traits.trait import Trait

class Move(Trait):

    @property
    def trait_id(self):
        return "move"

    def move(self):
        ...