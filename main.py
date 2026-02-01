import pgzrun
import random



WIDTH = 1200
HEIGHT = 600

TITLE = "SPACESHIP GAME"

score = 0
lives = 3
is_game_over = False
speed = 5
bullets = []
bugs = []


ship = Actor("spaceship")
ship.pos = (600, HEIGHT-60)


for i in range(8):
    bug = Actor("bug")
    bug.x = random.randint(0,WIDTH-80)
    bug.y = random.randint(-100,0)
    bugs.append(bug)



# function to display score
def display_score():
    screen.draw.text(f"score: {score}", (50,30))
    screen.draw.text(f"live: {lives}", (50,60))




def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("bullet")
        bullet.x = ship.x
        bullet.y = ship.y - 50
        bullets.append(bullet)


def draw():
    if lives > 0:
        screen.clear()
        screen.fill("red")
        ship.draw()
        for bullet in bullets:
            bullet.draw()
        for bug in bugs:
            bug.draw()
        display_score()
    else:
        game_over_screen()

def update():
    global score,lives


    #move ship left and right
    if keyboard.left:
        ship.x -= speed
        if ship.x <=0:
            ship.x = 0
    if keyboard.right:
        ship.x += speed
        if ship.x >= WIDTH:
            ship.x = WIDTH

        

    #move bullets
    for bullet in bullets:
        if bullet.y <= 0:
            bullets.remove(bullet)
        else:
            bullet.y -=10


    #move enemies
    for bug in bugs:
        bug.y += 5
        if bug.y > HEIGHT:
            bug.x = random.randint(0,WIDTH - 80)
            bug.y = random.randint(-100,0)


        #check for collision with bullet
        for bullet in bullets:
            if bug.colliderect(bullet):
                sounds.eep.play()
                score += 100
                bullets.remove(bullet)
                bugs.remove(bug)

        #check for collision with ship
        if bug.colliderect(ship):
            lives -= 1
            bugs.remove(bug)
            if lives == 0:
                game_over()

    #continously create new enemies
    if len(bugs) < 8:
        bug = Actor("bug")
        bug.x = random.randint(0,WIDTH - 80) 
        bug.y = random.randint(-100,0)
        bugs.append(bug)

def game_over():
    is_game_over = True

def game_over_screen():
    screen.clear()
    screen.fill("red")
    screen.draw.text("GAME OVER", (WIDTH / 2,HEIGHT / 2),fontsize=60, color="black") 
    screen.draw.text(f"TOTAL SCORE: {score}",(WIDTH / 2,HEIGHT / 2+60),fontsize = 40, color="black")
    screen.draw.text(f"press SPACE to play again",(WIDTH / 2,HEIGHT / 2+120),fontsize = 40, color="black")
    
    if keyboard.SPACE:
        restart_game() 




def restart_game():
    global score,lives,bullets,bugs



    score = 0
    lives = 3
    bullets = []
    bugs = []
    for i in range(8):
        bug = Actor("bug")
        bug.x = random.randint(0, WIDTH-80)
        bug.y = random.randint(-100,0)
        bugs.append(bug)




    

pgzrun.go()

