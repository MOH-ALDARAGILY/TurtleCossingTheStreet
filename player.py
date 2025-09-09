from turtle import Turtle

import game_properties


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape(game_properties.PLAYER_SHAPE)
        self.shapesize(
            game_properties.PLAYER_STRETCHING_FACTORS["width"],
            game_properties.PLAYER_STRETCHING_FACTORS["length"],
        )
        self.setheading(90)
        self.penup()
        self.color(game_properties.PLAYER_OUTLINE_COLOR, game_properties.PLAYER_COLOR)
        self.refresh()

    def refresh(self):
        self.setposition(game_properties.PLAYER_STARTING_POSITION)

    def cross(self):
        if self.ycor() > game_properties.WINDOW_HEIGHT / 2 - (
            game_properties.PLAYER_SIZE + 20
        ):
            return True
        return False

    def up(self):
        if (
            self.ycor()
            < game_properties.WINDOW_HEIGHT / 2 - game_properties.PLAYER_SIZE
        ):
            self.forward(game_properties.PLAYER_MOVE_DISTANCE)

    def down(self):
        if self.ycor() > -(
            game_properties.WINDOW_HEIGHT / 2 - game_properties.PLAYER_SIZE
        ):
            self.backward(game_properties.PLAYER_MOVE_DISTANCE)

    def east(self):
        if self.xcor() < game_properties.WINDOW_WIDTH / 2 - game_properties.PLAYER_SIZE:
            self.setx(self.xcor() + game_properties.PLAYER_MOVE_DISTANCE)

    def west(self):
        if self.xcor() > -(
            game_properties.WINDOW_WIDTH / 2 - game_properties.PLAYER_SIZE
        ):
            self.setx(self.xcor() - game_properties.PLAYER_MOVE_DISTANCE)
