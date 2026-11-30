import math
from sun import Sun
from planet import Planet
from gravity import Ugravity as U
class SolarS:
    def __init__(self):
        self.sun: Sun = None
        self.planets: list[Planet] = []

    def add_sun(self, Sun):
        self.sun = Sun
    def add_planets(self, new_planet):
        if new_planet not in self.planets:
            self.planets.append(new_planet)
        else:
            print("No dupes.")
    def print_planet(self):
        for planet in self.planets:
            print(planet)
    def move_planet(self):
        dt = .001  # Constant time interval for each solar system iteration.

        for planet in self.planets:
            # Move the distance covered in the interval dt
            planet.move_to(
                planet.get_p1() + dt * planet.get_v1(),
                planet.get_p2() + dt * planet.get_v2())

            # After move we need to calculate the new distance from the sun using the distance formula.
            dist_x = self.sun.get_p1() - planet.get_p1()
            dist_y = self.sun.get_p2() - planet.get_p2()
            new_distance = math.sqrt(dist_x**2 + dist_y**2)

            # Let's calculate our new acceleration so we can set our new velocity
            acc_x = U.G * self.sun.get_mass()*dist_x/new_distance**3
            acc_y = U.G * self.sun.get_mass()*dist_y/new_distance**3

            # Now let's calculate the new x and y velocities and update them for the planet
            planet.set_v1(planet.get_v1() + dt * acc_x)
            planet.set_v2(planet.get_v2() + dt * acc_y)

