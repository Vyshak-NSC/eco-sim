class Trait:

    def __init__(self, level=1):
        self.level = level
        self.active = True

    @property
    def trait_id(self):
        raise NotImplementedError

    def on_acquired(self, entity):
        pass

    def on_removed(self, entity):
        pass

    def get_strength(self):
        return self.level

    def upgrade(self, amount=1):
        self.level += amount

    def deactivate(self):
        self.active = False

    def activate(self):
        self.active = True