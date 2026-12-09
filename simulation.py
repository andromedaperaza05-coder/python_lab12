import turtle
import time


class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods

    def run(self):
        report_every = max(1, self.num_periods // 10)

        for period in range(self.num_periods):
            self.solar_system.move_planets()

            if (period + 1) % report_every == 0:
                print(f"After {period + 1} steps:")
                self.solar_system.show_planets()