

class Link:
    def __init__(self, manager, entity_id):
        self._manager = manager
        self.entity_id = entity_id
        
    def move(self, direction):
        return self._manager.try_move(self.entity_id, direction)