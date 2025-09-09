from turtle import Turtle

import game_properties


class Street(Turtle):
    def __init__(self):
        super().__init__()
        self.pensize(game_properties.LINE_WIDTH)
        self.color(game_properties.LINE_COLOR)
        self.lanes()

    def lane_line(self):
        self.penup()
        self.setx(-(game_properties.WINDOW_WIDTH / 2))
        for length in range(
            game_properties.WINDOW_WIDTH
            // (game_properties.LINE_SIZE + game_properties.LINE_SPACING)
        ):
            self.pendown()
            self.forward(game_properties.LINE_SIZE)
            self.penup()
            self.forward(game_properties.LINE_SPACING)
            self.setx(self.xcor() + length)

    def lanes(self):
        self.penup()
        self.sety(-(game_properties.WINDOW_HEIGHT / 2 - game_properties.LANE_SIZE / 2))
        for _ in range(game_properties.NUMBER_OF_LANES):
            self.lane_line()
            self.sety(self.ycor() + game_properties.LANE_SIZE)
