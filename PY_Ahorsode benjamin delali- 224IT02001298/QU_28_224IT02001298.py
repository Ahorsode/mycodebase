import turtle


def setup_turtle():
   
    screen = turtle.Screen()
    screen.title("French National Flag")
    screen.setup(width=600, height=400)  #  window size
    t = turtle.Turtle()
    t.speed(0)  # animation speed
    t.hideturtle()  #  the turtle cursor
    return t

def draw_rectangle(t, width, height, color):

    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    t.end_fill()
    
def draw_french_flag(t):
    
    flag_width = 450  # total flag width
    flag_height = 300  # flag height
    stripe_width = flag_width // 3  # width of each stripe

    
    t.penup()
    t.goto(-flag_width // 2, flag_height // 2)  # Start at top-left corner
    t.pendown()

    # blue stripe
    draw_rectangle(t, stripe_width, flag_height, "blue")
    
    # move to white stripe position
    t.penup()
    t.forward(stripe_width)
    t.pendown()
    
    # draw white stripe
    draw_rectangle(t, stripe_width, flag_height, "white")
    
    # Move to red stripe position
    t.penup()
    t.forward(stripe_width)
    t.pendown()
    
    
    draw_rectangle(t, stripe_width, flag_height, "red")


def main():
    
    t = setup_turtle()
    draw_french_flag(t)
    turtle.done()  #   window open until closed


main()
