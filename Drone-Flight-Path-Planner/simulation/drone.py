class Drone:

    def __init__(self, start_position):
        self.position = start_position
        self.path = []
        self.path_index = 0

    def set_path(self, path):
        self.path = path
        self.path_index = 0

    def move(self):
        if self.path and self.path_index < len(self.path):
            self.position = self.path[self.path_index]
            self.path_index += 1

    def has_reached_destination(self):
        return (
            bool(self.path)
            and self.path_index >= len(self.path)
        )