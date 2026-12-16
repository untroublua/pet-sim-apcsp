from turtle import Turtle

from fonts import MEDIUM_FONT
from screen import SCREEN

status_writer = Turtle()
status_writer.up()
status_writer.ht()
status_writer.goto(-40, -300)

def message(text: str):
    status_writer.write(text, True, "left", MEDIUM_FONT)
    SCREEN.ontimer(status_writer.clear, 5000)
