

class Link:
    def __init__(self, manager, entity_id):
        self._manager = manager
        self.entity_id = entity_id
    
    def request(self, action, arg):
        ...
        