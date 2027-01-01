"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit: int = 20):
        self.limit = limit

    def wants_to_roll(self, game):
        return not (game.turn_total >= self.limit) | (
            game.scores[game.player] + game.turn_total >= game.goal
        )
