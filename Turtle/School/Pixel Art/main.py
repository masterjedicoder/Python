import turtle

# Set up the screen
wn = turtle.Screen()
wn.bgcolor("white")

# Create a new turtle
pixel = turtle.Turtle()
pixel.speed(0)

# Define the size of the pixel
pixel_size = 20

# Define the pixel art pattern
pixel_art = [
    ['wt', 'wt', 'br', 'wt', 'wt'],
    ['wt', 'br', 'br', 'br', 'wt'],
    ['br', 'br', 'br', 'br', 'br'],
    ['wt', 'br', 'br', 'br', 'wt'],
    ['wt', 'wt', 'br', 'wt', 'or']
]

# Define the colors
colors = {
    'br': 'brown',  # RGB for brown
    'wt': 'white',  # RGB for white
    'rd': 'red',  # RGB for red
    'bl': 'blue',  # RGB for blue
    'gr': 'green',  # RGB for green
    'yl': 'yellow',  # RGB for yellow
    'pk': 'pink',  # RGB for pink
    'pr': 'purple',  # RGB for purple
    'or': 'orange',  # RGB for orange
    'cy': 'cyan',  # RGB for cyan
    'mg': 'magenta',  # RGB for magenta
    'gy': 'gray',  # RGB for gray
}

# Function to draw a pixel
def draw_pixel(color, x, y):
    pixel.penup()
    pixel.goto(x, y)
    pixel.pendown()
    pixel.fillcolor(colors[color])
    pixel.pencolor(colors[color])
    pixel.begin_fill()
    for _ in range(4):
        pixel.forward(pixel_size)
        pixel.right(90)
    pixel.end_fill()

# Draw the pixel art
for i in range(len(pixel_art)):
    for j in range(len(pixel_art[i])):
        draw_pixel(pixel_art[i][j], j * pixel_size, -i * pixel_size)

# Hide the turtle
pixel.hideturtle()
turtle.done()