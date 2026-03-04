import turtle
import time
import random

delay = 0.15
score = 0
high_score = 0

# Set up the screen
wn = turtle.Screen()
apple_image = "APPLE12.gif"
wn.addshape(apple_image)
wn.title("Snake Game")
wn.bgcolor("lavender")
wn.setup(width=600, height=600)
wn.tracer(0) # Turns off the screen updates

# --- Drawing the Checkered Background ---
bg_pen = turtle.Turtle()
bg_pen.speed(0)
bg_pen.shape("square")
bg_pen.penup()
bg_pen.hideturtle()

def draw_checkerboard():
    square_size = 20
    # Loop through the grid (600x600 screen goes from -300 to 300)
    for y in range(-300, 300, square_size):
        for x in range(-300, 300, square_size):
            # The "if" logic creates the alternating pattern
            if (x + y) // square_size % 2 == 0:
                bg_pen.goto(x + 10, y + 10) # Offset to center the 20x20 stamp
                bg_pen.color("#d5d1f1")     # A slightly darker lavender
                bg_pen.stamp()

draw_checkerboard()
# ----------------------------------------

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("teal")
head.penup()
head.goto(10,10)
head.direction = "stop"

# Snake food
food = turtle.Turtle()
food.speed(0)
food.shape(apple_image)
food.penup()
food.goto(10,110)

segments = []

# Pen for scoring
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 24, "normal"))

# Functions to control movement
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# Keyboard bindings
wn.listen()

#Arrow Keys
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

#WASD Keys
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

# Main game loop
while True:
    wn.update()

    # Check for collision with border
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"

        # Hide the segments
        for segment in segments:
            segment.goto(1000, 1000)
        
        segments.clear()
        score = 0
        pen.clear()
        pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    # Check for collision with food
    if head.distance(food) < 20:
        x = random.randrange(-280, 280, 2)
        y = random.randrange(-280, 280, 2)
        food.goto(x, y)

        # Add a segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("lightseagreen")
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score > high_score:
            high_score = score
        
        pen.clear()
        pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    # Move the end segments first in reverse order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # Move segment 0 to where the head is
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)

    move()    

    # Check for body collisions
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear()
            score = 0
            pen.clear()
            pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    time.sleep(delay)

wn.mainloop()
