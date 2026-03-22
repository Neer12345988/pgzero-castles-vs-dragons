import pgzrun
import random

WIDTH = 1200
HEIGHT = 600
TITLE = "Castle vs dragons"
CENTRE_X = 600
CENTRE_Y = 300
CENTRE = (CENTRE_X, CENTRE_Y)

is_game_over = False
dragons_killed = 0
lives = 3
dragons = []
bullets = []
SPEED = 5

# Create the player
player = Actor("castle")
player.pos = (CENTRE_X, HEIGHT - 60)

# Create the enemies
def create_enemies():
    for i in range(8):
        dragon = Actor("dragon")
        dragon.x = random.randint(0, WIDTH - 80)
        dragon.y = random.randint(-100, 0)
        dragons.append(dragon)

# Display the score
def score_display():
    screen.draw.text(f"Dragons killed: {dragons_killed}", (50, 30))
    screen.draw.text(f"Lives left: {lives}", (50, 60))

def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("bullet")
        bullet.x = player.x
        bullet.y = player.y - 50
        bullets.append(bullet)

def draw():
    if lives > 0:
        screen.clear()
        screen.fill("#05e836")
        player.draw()
        for dragon in dragons:
            dragon.draw()
        for bullet in bullets:
            bullet.draw()
        score_display()
    else:
        game_over_screen()

def update():
    global dragons_killed, lives

    if keyboard.left:
        player.x -= 5
        if player.x <= 0:
            player.x = 0
    
    elif keyboard.right:
        player.x += 5
        if player.x >= WIDTH:
            player.x = WIDTH

    # Move bullets

    for bullet in bullets:
        if bullet.y <= 0:
            bullets.remove(bullet)
        else:
            bullet.y -= 10
        
    # Move enemies
    
    for dragon in dragons:
        if dragon.y >= HEIGHT:
           dragon.x = random.randint(0, WIDTH - 80)
           dragon.y = random.randint(-100, 0) 

        else:
            dragon.y += 5
        # Check if enemy has been shot
        for bullet in bullets:
            if dragon.colliderect(bullet):
                if lives > 0: 
                    dragons.remove(dragon)
                    bullets.remove(bullet)
                    dragons_killed += 1
                    # sounds.eep.play()
                else:
                    dragons_killed += 0

        # Check if defender has been attacked
        if dragon.colliderect(player):
            lives -= 1
            if lives > 0:
                dragons.remove(dragon)
            if lives == 0:
                is_game_over = True

    # Keep creating enemies
    if len(dragons) < 8:
        dragon = Actor("dragon")
        dragon.x = random.randint(0, WIDTH - 80)
        dragon.y = random.randint(-100, 0)
        dragons.append(dragon)

def game_over_screen():
    screen.clear()
    screen.fill("#000000")
    screen.draw.text("GAME OVER", (CENTRE_X, CENTRE_Y), fontsize = 60, color = "#fc1111")
    screen.draw.text(f"Dragons killed: {dragons_killed}", (CENTRE_X, CENTRE_Y + 50), fontsize = 30, color = "#fc1111")
    screen.draw.text("Press SPACE to play again", (CENTRE_X, CENTRE_Y + 70), fontsize = 24, color = "#fc1111")
    if keyboard.SPACE:
        restart_game()

def restart_game():
    global dragons_killed, bullets, lives, dragons
    dragons_killed = 0
    lives = 3
    dragons = []
    bullets = []
    for i in range(8):
        dragon = Actor("dragon")
        dragon.x = random.randint(0, WIDTH - 80)
        dragon.y = random.randint(-100, 0)
        dragons.append(dragon)

pgzrun.go()