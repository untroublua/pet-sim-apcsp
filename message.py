from turtle import Turtle

from fonts import MEDIUM_FONT
from screen import SCREEN

status_writer = Turtle()
status_writer.up()
status_writer.ht()
status_writer.goto(-40, -300)

def message(text: str):
    status_writer.clear()
    status_writer.write(text, align="left", font=MEDIUM_FONT)
    SCREEN.ontimer(status_writer.clear, 5000)
