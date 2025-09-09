from turtle import Turtle

import random
import game_properties


class Car(Turtle):
    def __init__(self, color):
        super().__init__()
        self.move_distance = game_properties.CAR_STARTING_MOVE_DISTANCE
        self.penup()
        self.color(color)
        self.shape(game_properties.CAR_SHAPE)
        self.shapesize(
            game_properties.CAR_STRETCHING_FACTOR["width"],
            game_properties.CAR_STRETCHING_FACTOR["length"],
        )

    def move(self):
        if self.xcor() < -(
            game_properties.WINDOW_WIDTH / 2
            + game_properties.CAR_SIZE
            * game_properties.CAR_STRETCHING_FACTOR["length"]
            / 2
        ):
            self.setx(
                game_properties.WINDOW_WIDTH / 2
                + game_properties.CAR_SIZE
                * game_properties.CAR_STRETCHING_FACTOR["length"]
                / 2
            )
            self.color(random.choice(game_properties.COLORS))
        else:
            self.setx(self.xcor() - self.move_distance)

    def next_speed(self):
        self.move_distance += game_properties.CAR_MOVE_INCREMENT

    def hit(self, player):
        if (
            self.ycor()
            - (
                game_properties.CAR_SIZE
                * game_properties.CAR_STRETCHING_FACTOR["width"]
                / 2
                + game_properties.PLAYER_SIZE / 2
            )
            < player.ycor()
            < self.ycor()
            + (
                game_properties.CAR_SIZE
                * game_properties.CAR_STRETCHING_FACTOR["width"]
                / 2
                + game_properties.PLAYER_SIZE / 2
            )
        ):
            return (
                self.distance(player.position())
                < game_properties.CAR_SIZE
                * game_properties.CAR_STRETCHING_FACTOR["length"]
                / 2
            )
        return False

    def get_color(self):
        return self.fillcolor()
