from turtle import Turtle
import game_properties

TEXT_MARGIN = 80


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = game_properties.STARTING_LEVEL
        self.initiate()
        self.update()

    def initiate(self):
        self.hideturtle()
        self.penup()
        self.teleport(
            -(game_properties.WINDOW_WIDTH / 2 - TEXT_MARGIN),
            game_properties.WINDOW_HEIGHT / 2 - TEXT_MARGIN,
        )
        self.pencolor(game_properties.SCORE_FORMAT["color"])

    def update(self):
        self.clear()
        self.write(f"Level: {self.level}", font=game_properties.SCORE_FORMAT["font"])

    def next_level(self):
        self.level += 1
        self.update()

    def game_over(self):
        self.setposition(0, 0)
        self.pencolor(game_properties.GAME_OVER_FORMAT["color"])
        self.write(
            "GAME OVER",
            game_properties.GAME_OVER_FORMAT["move"],
            game_properties.GAME_OVER_FORMAT["alignment"],
            game_properties.GAME_OVER_FORMAT["font"],
        )
