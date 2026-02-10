import turtle
import math

# Set up the screen
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("black")
screen.title("Beautiful Turtle Design")

# Create turtle object
t = turtle.Turtle()
t.speed(0)  # Fastest speed

def draw_circle(radius, color):
    """Draw a filled circle"""
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_polygon(sides, size, color):
    """Draw a filled polygon"""
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(sides):
        t.forward(size)
        t.right(360 / sides)
    t.end_fill()

def draw_spiral(radius, color, loops=5):
    """Draw a spiral pattern"""
    t.pencolor(color)
    t.pensize(2)
    angle = 0
    for i in range(360 * loops):
        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        t.goto(x, y)
        angle += 1
        radius -= 0.1

def draw_mandala(size, layers, color_list):
    """Draw a mandala-like pattern"""
    for layer in range(layers):
        t.penup()
        t.goto(0, 0)
        t.pendown()
        current_color = color_list[layer % len(color_list)]
        t.pencolor(current_color)
        
        for _ in range(12):
            draw_polygon(6, size - (layer * 20), current_color)
            t.right(30)

# Color palette
colors = ["#FF006E", "#FB5607", "#FFBE0B", "#8338EC", "#3A86FF", "#06FFB4"]

# Draw main design
t.penup()
t.goto(0, 0)
t.pendown()

# Draw concentric circles with different colors
for i in range(6):
    t.penup()
    t.goto(0, -150 + (i * 50))
    t.pendown()
    draw_circle(50, colors[i])

# Draw spiral arms
t.penup()
t.goto(0, 0)
t.pendown()

for angle in range(0, 360, 60):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.setheading(angle)
    
    for step in range(20):
        t.pencolor(colors[step % len(colors)])
        t.pensize(2)
        t.forward(10)
        t.right(5)

# Draw decorative squares
t.penup()
square_distance = 100
for i in range(4):
    angle = i * 90
    x = square_distance * math.cos(math.radians(angle))
    y = square_distance * math.sin(math.radians(angle))
    t.goto(x, y)
    draw_polygon(4, 40, colors[i % len(colors)])

# Draw center circle
t.penup()
t.goto(0, 0)
t.pendown()
draw_circle(30, colors[4])

# Hide turtle and display
t.hideturtle()
screen.update()

# Keep window open
turtle.done()