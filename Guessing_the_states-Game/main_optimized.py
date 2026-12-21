"""Optimized: build a {state: (x, y)} dict once instead of filtering the
DataFrame on every guess (O(1) lookup), set for guessed/missing states."""
import turtle

import pandas

states = pandas.read_csv("50_states.csv")
coords = {row.state: (int(row.x), int(row.y)) for row in states.itertuples()}

screen = turtle.Screen()
screen.title("U.S. States Game")
screen.addshape("blank_states_img.gif")
turtle.shape("blank_states_img.gif")
writer = turtle.Turtle(visible=False)
writer.penup()

guessed = set()
while len(guessed) < 50:
    answer = screen.textinput(f"{len(guessed)}/50 Guess the state name",
                              "What's another state name?")
    if answer is None or answer.title() == "Exit":
        break
    answer = answer.title()
    if answer in coords and answer not in guessed:
        guessed.add(answer)
        writer.goto(coords[answer])
        writer.write(answer)

missing = sorted(set(coords) - guessed)
pandas.DataFrame({"state": missing}).to_csv("states_to_learn.csv", index=False)
screen.exitonclick()
