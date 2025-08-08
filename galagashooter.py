import pgzrun, pyautogui, random
WIDTH, HEIGHT = pyautogui.size()
galaga = Actor("galaga", (WIDTH // 2, HEIGHT -100))
direction = 1
def draw():
    galaga.draw()
def update():
    global direction
    galaga.x += direction
    if galaga.x < 0 or galaga.x > WIDTH:
        direction *= -1
        
def on_key_down(key):
    if key == keys.LEFT:
        galaga.x -= 10
    elif key == keys.RIGHT:
        galaga.x += 10
    

pgzrun.go()