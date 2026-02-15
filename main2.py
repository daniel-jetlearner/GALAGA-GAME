import pgzrun
import random



HEIGHT = 600
WIDTH = 1200

TITLE = "POKEMON GAME"

speed = 5
score = 0
lives = 5
game_over = False
pokeball = []
pikas = []


ash = Actor("ash")
ash.pos = (600,HEIGHT-60)


for i in range(8):
    pika = Actor("pika")
    pika.x = random.randint(0,WIDTH-80)
    pika.y = random.randint(-100,0)
    pikas.append(pika)



def display_score():
    screen.draw.text(f"score: {score}",(50,30))
    screen.draw.text(f"lives: {lives}",(60,40))



def on_key_down(key):
    if key == keys.SPACE:
        ball = Actor("pokeball")
        ball.x = ash.x
        ball.y = ash.y - 50
        pokeball.append(ball)




def draw():
    if lives > 0:
        screen.clear()
        screen.blit("volcano", (0,0))
        ash.draw()
        for ball in pokeball:
            ball.draw()
        for pika in pikas:
            pika.draw()
        display_score()
    else:
        game_over_screen()


def update():
    global lives,score                          

    if keyboard.left:
        ash.x -= speed
        if ash.x <=0:
            ash.x = 0 
    if keyboard.right:
        ash.x += speed
        if ash.x >= WIDTH:
            ash.x = WIDTH




    for ball in pokeball:
            if ball.y <= 0:
                pokeball.remove(ball)
            else:
                ball.y -=10


    
    for pika in pikas:
                pika.y += 5
                if pika.y > HEIGHT:
                    pika.x = random.randint(0,WIDTH - 80)
                    pika.y = random.randint(-100,0)

                
               
        
                for ball in pokeball:
                    if pika.colliderect(ball):
                        sounds.eep.play()
                        score += 100
                        pokeball.remove(ball)
                        pikas.remove(pika)

                if pika.colliderect(ash):
                    lives -= 1
                    pikas.remove(pika)
                    if lives == 0:
                        game_over()

            #continously create new enemies
    if len(pikas) < 8:
        pika = Actor("pika")
        pika.x = random.randint(0,WIDTH - 80) 
        pika.y = random.randint(-100,0)
        pikas.append(pika)

                
def game_over():
    global is_game_over
    is_game_over = True
           

def game_over_screen():
    screen.clear()
    screen.blit("skull", (0,0))
    screen.draw.text("GAME OVER", (WIDTH / 2,HEIGHT / 2),fontsize=60)
    screen.draw.text(f"TOTAL SCORE: {score}",(WIDTH / 2,HEIGHT / 2+60),fontsize = 40, color="white")
    screen.draw.text(f"press SPACE to play again",(WIDTH / 2,HEIGHT / 2+120),fontsize = 40, color="white")
           
    
    if keyboard.SPACE:
        restart_game() 




def restart_game():
    global score,lives,bullets,pikas



    score = 0
    lives = 3
    bullets = []
    pikas = []
    for i in range(8):
        pika = Actor("pika")
        pika.x = random.randint(0, WIDTH-80)
        pika.y = random.randint(-100,0)
        pikas.append(pika)





pgzrun.go()



            


 



