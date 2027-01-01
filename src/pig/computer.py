"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit: int):
        self.limit = limit

    def wants_to_roll(self, game):
        if game.turn_total >= self.limit:
            return False
        return True
