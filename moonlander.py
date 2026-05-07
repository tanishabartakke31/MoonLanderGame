import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("Lunar Landing")
screen.bgcolor("black")
screen.tracer(0)

# Register image
screen.addshape("lander.gif")

# Create lander
lander = turtle.Turtle()
lander.shape("lander.gif")
lander.shapesize(stretch_wid=0.25, stretch_len=0.5)
lander.penup()
lander.goto(0, 250)

lander.dy = 0
lander.dx = 0

# Create ground
ground = turtle.Turtle()
ground.penup()
ground.goto(-400, -250)
ground.pendown()
ground.color("gray")

ground.begin_fill()
ground.goto(400, -250)
ground.goto(400, -300)
ground.goto(-400, -300)
ground.goto(-400, -250)
ground.end_fill()

# Physics
gravity = -0.025
thrust = 0.8

# Fuel
fuel = 15

# Landing spot
landing_spot = random.randint(-300, 300)

landing_marker = turtle.Turtle()
landing_marker.penup()
landing_marker.goto(landing_spot, -250)
landing_marker.shape("circle")
landing_marker.color("yellow")
landing_marker.shapesize(0.8)

# Controls
def go_left():
    lander.dx -= 0.25

def go_right():
    lander.dx += 0.25

def fire_thruster():
    global fuel

    if fuel > 0:
        lander.dy += thrust
        fuel -= 1
        print("Fuel remaining:", fuel)

    else:
        print("Out of fuel!")

screen.listen()
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")
screen.onkeypress(fire_thruster, "space")

# Game loop
def game_loop():

    lander.dy += gravity

    lander.sety(lander.ycor() + lander.dy)
    lander.setx(lander.xcor() + lander.dx)

    # Ground collision
    if lander.ycor() <= -150:

        if abs(lander.xcor() - landing_spot) < 10 and abs(lander.dy) < 3:
            print("Successful Landing!")

        else:
            print("You crashed!")

        return

    # Out of bounds
    if lander.xcor() >= 400 or lander.xcor() <= -400:
        print("Out of bounds! Game Over!")
        return

    screen.update()
    screen.ontimer(game_loop, 50)

game_loop()

screen.mainloop()