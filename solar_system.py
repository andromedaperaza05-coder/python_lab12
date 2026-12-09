import math


class SolarSystem:
    def __init__(self):
        self.the_sun = None
        self.planets = []

    def add_sun(self, the_sun):
        self.the_sun = the_sun

    def add_planet(self, new_planet):
        self.planets.append(new_planet)

    def show_planets(self):
        for planet in self.planets:
            print(planet)

    G = 6.67430e-11
    def move_planets(self):
        dt = 0.001

        for planet in self.planets:
            # Move using the planet's current velocity.
            planet.move_to(
                planet.get_x_pos() + dt * planet.get_x_vel(),
                planet.get_y_pos() + dt * planet.get_y_vel()
            )

            # Vector from the planet toward the Sun.
            dx = self.the_sun.get_x_pos() - planet.get_x_pos()
            dy = self.the_sun.get_y_pos() - planet.get_y_pos()
            distance = math.sqrt(dx**2 + dy**2)

            # Acceleration due to gravity.
            acc_x = self.G * self.the_sun.get_mass() * dx / distance**3
            acc_y = self.G * self.the_sun.get_mass() * dy / distance**3

            # Update velocity.
            planet.set_x_vel(planet.get_x_vel() + dt * acc_x)
            planet.set_y_vel(planet.get_y_vel() + dt * acc_y)

if __name__ == "__main__":
    from planet import Planet
    from sun import Sun

    solar_system = SolarSystem()
    solar_system.add_sun(Sun("SOL", 5000, 10000000, 5800))

    earth = Planet("EARTH", 47.5, 1, 25, 5.0, 200.0, "green")
    solar_system.add_planet(earth)

    print("Before:")
    solar_system.show_planets()

    solar_system.move_planets()

    print("After one step:")
    solar_system.show_planets()