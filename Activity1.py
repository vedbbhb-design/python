import turtle

screen = turtle.Screen()
screen.setup(500, 500)
screen.bgcolor("lightblue")
screen.title("Turtle Calculator")

pen = turtle.Turtle(visible=False)
pen.penup()

W, H = 60, 40
buttons = [
    ("7", -140, 100), ("8", -70, 100), ("9", 0, 100), ("/", 70, 100),
    ("4", -140, 40), ("5", -70, 40), ("6", 0, 40), ("*", 70, 40),
    ("1", -140, -20), ("2", -70, -20), ("3", 0, -20), ("-", 70, -20),
    ("0", -140, -80), (".", -70, -80), ("=", 0, -80), ("+", 70, -80),
    ("C", 140, 100),
]

def draw_button(x, y, label):
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor("white")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(W)
        pen.right(90)
        pen.forward(H)
        pen.right(90)
    pen.end_fill()
    pen.penup()
    pen.goto(x + W/2, y - H + 6)
    pen.write(label, align="center", font=("Arial", 16, "normal"))

for label, x, y in buttons:
    draw_button(x, y, label)

title = turtle.Turtle(visible=False)
title.penup()
title.goto(-150, 180)
title.write("Turtle Calculator", font=("Arial", 24, "bold"))

temp = turtle.Turtle(visible=False)
temp.penup()
temp.goto(-140, 130)

expr = ""

def update_display():
    temp.clear()
    temp.write(expr if expr else "0", font=("Arial", 24, "normal"))


def click(x, y):
    global expr
    for label, bx, by in buttons:
        if bx < x < bx + W and by - H < y < by:
            if label == "=":
                try:
                    expr = str(eval(expr))
                except Exception:
                    expr = "Error"
            elif label == "C":
                expr = ""
            else:
                if expr == "Error":
                    expr = ""
                expr += label
            update_display()
            break

screen.onclick(click)
update_display()
turtle.done()