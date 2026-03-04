import turtle

def setup_screen():
    """Set up the turtle screen with a white background and centered."""
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Flag of Japan")
    screen.setup(width=800, height=600)
    return screen

def create_turtle():
    """Create and configure a turtle object."""
    t = turtle.Turtle()
    t.speed(0)  # Fastest animation speed
    t.penup()
    return t

def draw_rectangle(t, width, height, color, x, y):
    """
    Draw a rectangle with given dimensions and color at specified position.
    
    Args:
        t: Turtle object
        width: Width of the rectangle
        height: Height of the rectangle
        color: Fill color
        x: x-coordinate of bottom-left corner
        y: y-coordinate of bottom-left corner
    """
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()
    t.penup()

def draw_circle(t, radius, color, x, y):
    """
    Draw a circle with given radius and color at specified position.
    
    Args:
        t: Turtle object
        radius: Radius of the circle
        color: Fill color
        x: x-coordinate of center
        y: y-coordinate of center
    """
    t.goto(x, y - radius)  # Position turtle at bottom of circle
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()
    t.penup()

def draw_japanese_flag():
    """Main function to draw the Japanese flag."""
    screen = setup_screen()
    t = create_turtle()
    
    # Flag proportions (Japan's flag has 2:3 ratio)
    flag_width = 300
    flag_height = 200
    
    # Draw white rectangle (flag background)
    draw_rectangle(t, flag_width, flag_height, "white", -flag_width/2, -flag_height/2)
    
    # Draw red circle (sun symbol)
    circle_radius = flag_height * 3/10  # Official proportion: diameter is 3/5 of height
    draw_circle(t, circle_radius, "red", 0, 0)
    
    # Hide turtle and display
    t.hideturtle()
    screen.mainloop()

# Run the program
draw_japanese_flag()