from turtle import Screen

import time
import game_properties

from car_manager import CarManager
from player import Player
from scoreboard import ScoreBoard
from street import Street

screen = Screen()
screen.title(game_properties.WINDOW_TITLE)
screen.setup(
    game_properties.WINDOW_WIDTH,
    game_properties.WINDOW_HEIGHT,
    game_properties.WINDOW_START_X,
    game_properties.WINDOW_START_Y,
)
screen.bgcolor(game_properties.WINDOW_BACKGROUND_COLOR)
screen.tracer(0)

player = Player()
cars = CarManager()
scoreboard = ScoreBoard()
street = Street()

screen.listen()

screen.onkeypress(player.up, "Up")
screen.onkeypress(player.down, "Down")
screen.onkeypress(player.west, "Left")
screen.onkeypress(player.east, "Right")

screen.onkeypress(player.up, "w")
screen.onkeypress(player.down, "s")
screen.onkeypress(player.west, "a")
screen.onkeypress(player.east, "d")


def wait():
    time.sleep(1)


def game():
    screen.update()
    cars.move()
    if cars.accident(player):
        scoreboard.game_over()
    else:
        if player.cross():
            wait()
            player.refresh()
            cars.refresh()
            cars.next_level()
            scoreboard.next_level()
        screen.ontimer(game, game_properties.GAME_SPEED)


game()
screen.exitonclick()
