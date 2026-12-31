import pygame
import random
pygame.display.init()
pygame.font.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
running = True
snake_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
snake_body = [snake_pos.copy()]
snake_length = 1
direction = "right"
next_direction = "right"
game_over = False
def move_direction():
    if direction=="right":
        snake_pos.x+=5
    if direction=="left":
        snake_pos.x-=5
    if direction=="up":
        snake_pos.y-=5
    if direction=="down":
        snake_pos.y+=5
def draw_grid():
    for row in range(0,1280,40):
        for col in range(0,720,40):
            square=pygame.Rect(row,col,40,40)
            if (row//40+col//40)%2==0:
                pygame.draw.rect(screen,"green", square)
            else:
                pygame.draw.rect(screen,"#006400", square)
def check_outbounds():
    if 0<=snake_pos.x<=1240 and 0<=snake_pos.y<=680:
        return False
    return True
def create_apple():
    x_apple = random.randint(0,(1280//40)-1)
    y_apple = random.randint(0,(720//40)-1)
    while pygame.Vector2(x_apple*40, y_apple*40) in snake_body:
        x_apple = random.randint(0,(1280//40)-1)
        y_apple = random.randint(0,(720//40)-1)
    return pygame.Vector2(x_apple*40,y_apple*40)
def update_snakebody(snake_pos):
    snake_body.insert(0,snake_pos)
    while len(snake_body)>snake_length:
        snake_body.pop()
def new_game():
    global snake_pos, snake_body, snake_length, direction, next_direction, apple_coords, game_over
    snake_pos = pygame.Vector2(screen.get_width()/2, screen.get_height()/2)
    snake_body = [snake_pos.copy()]
    snake_length = 1
    direction = "right"
    next_direction = "right"
    apple_coords = create_apple()
    game_over = False
apple_coords = create_apple()
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
    screen.fill("green")
    draw_grid()
    for s in range(len(snake_body)):
        pygame.draw.rect(screen, "blue", (snake_body[s].x,snake_body[s].y,40,40))
    pygame.draw.circle(screen, "red", apple_coords+pygame.Vector2(20,20),20)
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and direction!= "down":
            next_direction="up"
        if keys[pygame.K_s] and direction!="up":
            next_direction="down"
        if keys[pygame.K_d] and direction!="left":
            next_direction="right"
        if keys[pygame.K_a] and direction!="right":
            next_direction="left"
        move_direction()
        if check_outbounds():
            game_over = True
        if snake_pos.x%40==0 and snake_pos.y%40==0:
            update_snakebody(snake_pos.copy())
            if snake_body[0] in snake_body[1:]:
                game_over = True
            if apple_coords==snake_body[0]:
                snake_length+=1
                apple_coords = create_apple()
            direction = next_direction
    else:
        popup = pygame.font.SysFont(None, 50)
        textsurface = popup.render("You ate " + str(snake_length-1) + " apples! Click space to play again!", True, "white")
        screen.blit(textsurface, (250,720//2))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            new_game()
    pygame.display.flip()
    clock.tick(60)
# use %40 for x and y to switch direction
# make a grid

