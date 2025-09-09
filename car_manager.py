from car import Car

import random
import game_properties


class CarManager:
    def __init__(self):
        self.cars = []
        self.generate()
        self.refresh()
        self.move()

    def generate(self):
        for _ in range(game_properties.CARS_NUMBER):
            self.cars.append(Car(random.choice(game_properties.COLORS)))
        self.set_y()

    def set_y(self):
        y = -(
            game_properties.WINDOW_HEIGHT / 2
            - (
                game_properties.LANE_SIZE
                + game_properties.CAR_SIZE
                + game_properties.PLAYER_SIZE
            )
        )
        for each_lane_cars in range(
            0, game_properties.CARS_NUMBER, game_properties.CARS_IN_LANE
        ):
            for car in range(
                each_lane_cars, each_lane_cars + game_properties.CARS_IN_LANE
            ):
                self.cars[car].sety(y)
            y += game_properties.LANE_SIZE * 2

    def set_x(self):
        for each_lane_cars in range(
            0, game_properties.CARS_NUMBER, game_properties.CARS_IN_LANE
        ):
            x = random.randint(
                1,
                game_properties.WINDOW_WIDTH // 2
                - game_properties.CAR_SIZE
                * game_properties.CAR_STRETCHING_FACTOR["length"],
            ) * random.choice([-1, 1])
            for car in range(
                each_lane_cars, each_lane_cars + game_properties.CARS_IN_LANE
            ):
                self.cars[car].setx(x)
                x += (
                    game_properties.CAR_SIZE
                    * game_properties.CAR_STRETCHING_FACTOR["length"]
                ) * (1 + random.random())

    def refresh(self):
        self.set_x()

    def move(self):
        for car in self.cars:
            car.move()

    def next_level(self):
        for car in self.cars:
            car.next_speed()

    def accident(self, player):
        for car in self.cars:
            if car.hit(player):
                return True
        return False
