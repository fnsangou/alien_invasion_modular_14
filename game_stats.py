
class GameStats:
    def __init__(self, starting_ships):
        self.starting_ships = starting_ships
        self.reset()

    def reset(self):
        self.ships_left = self.starting_ships
