class Sun:
    def __init__(self, name, radius, mass, temp):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.temp = temp
        self.x = 0.0
        self.y = 0.0

    def get_mass(self):
        return self.mass

    def get_x_pos(self):
        return self.x

    def get_y_pos(self):
        return self.y

    def __str__(self):
        return f"{self.name}: position=({self.x}, {self.y}), mass={self.mass}"

if __name__ == "__main__":
    the_sun = Sun("SOL", 5000, 10000000, 5800)
    print(the_sun)