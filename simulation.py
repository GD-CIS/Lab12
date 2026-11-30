import turtle
from sun import Sun
from solar_system import SolarS
from planet import Planet
class Simulation:

    def __init__(self, solar_system, width, height, periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.periods = periods
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.screen = turtle.Screen()
        self.screen.setup(width = self.width, height = self.height)
        self.screen.bgcolor("black")


    def run(self):
        self.solar_system.print_planet()
        for a_move in range(self.periods):
            self.solar_system.move_planet()
            self.solar_system.print_planet()

    def freeze(self):
        self.screen.exitonclick()

if __name__ == '__main__':
    solar_system = SolarS()
    simulation = Simulation(solar_system, 500, 500, 200000)

    the_sun = Sun("SOL", 5000, 10000000, 5800, 0, 0)
    solar_system.add_sun(the_sun)

    earth = Planet("EARTH", 50.0, 75, 100, 75, 0, 100, 500, "green")
    solar_system.add_planets(earth)

    mars = Planet("MARS", 40.5, 150, 85, 125, 0, 100, 400, "red")
    solar_system.add_planets(mars)


    simulation.run()