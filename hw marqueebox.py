import pgzrun

HEIGHT = 650
WIDTH = 870

marqueemsg = "happy birthday"
marqueebox = Rect(0, 0, 870, 80)

def draw():
    screen.fill("black")
    screen.draw.filled_rect(marqueebox, "red")
    screen.draw.textbox(marqueemsg, marqueebox, color="black")

def movemarquee():
    marqueebox.x -= 3
    if marqueebox.right < 0:
        marqueebox.left = WIDTH

def update():
    movemarquee()

pgzrun.go()
