import turtle
from processing import *

# Maze layout, 1 is wall, 0 is path, P is player start, G is goal
maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 1, 0, 1, 0, 1],
    [1, 0, 'P', 0, 1, 1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 'G', 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

# Create screen
win = turtle.Screen()
win.bgcolor("black")
win.setup(width=800, height=600)  # Set width and height

# Create player
player = turtle.Turtle()
player.color("blue")
player.shape("turtle")
player.penup()  # Lift the player's pen up

# Create walls
wall = turtle.Turtle()
wall.color("white")
wall.shape("square")
wall.penup()  # Lift the wall's pen up

# Draw maze
for y in range(len(maze)):
    for x in range(len(maze[y])):
        character = maze[y][x]
        screen_x = -150 + (x * 24)
        screen_y = 150 - (y * 24)

        if character == 1:
            wall.goto(screen_x, screen_y)
            wall.stamp()
        elif character == 'G':
            wall.goto(screen_x, screen_y)
            wall.stamp()
            goal = (screen_x, screen_y)
        elif character == 'P':
            player.goto(screen_x, screen_y)

# Move player
def move_player(direction):
    if direction == 'w':
        player.setheading(90)
    elif direction == 's':
        player.setheading(270)
    elif direction == 'a':
        player.setheading(180)
    elif direction == 'd':
        player.setheading(0)
    player.forward(24)
    if(player.xcor(), player.ycor()) == goal:
        print("You reached the goal!")
        win.bye()

# Key press handler
def keyPressed():
    #global key
    if keyboard.keyCode == 37:  # Left key
        move_player('a')
    elif keyboard.keyCode == 39:  # Right key
        move_player('d')
    """elif key == 'w':  # Up key
        move_player('w')
    elif key == 's':  # Down key
        move_player('s')
    """
