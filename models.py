class pokemon:
    def __init__(self, id: int, name: str, attack: int, live: int, type: str):
        self.id = id
        self.name = name
        self.attack = attack
        self.live = live
        self.type = type
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "attack": self.attack,
            "live": self.live,
            "type": self.type
        }