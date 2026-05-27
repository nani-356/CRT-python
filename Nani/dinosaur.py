# dino = r"""
 
#                 ___
#                / _)
#        _^^^ _ / /
#       .       
#  ___ /        /
#  <___.|__|-|__|
# """
# print("Here comes the dinosaur!🦕")
# print(dino)


# import pygame
# import sys
# pygame.init()
# screen =pygame.display.set_model((600,200))
# clock=pygame.time.clock()

# #Dino as a rectangle
# dino=pygame.rect(50,150,40,40)
# gravity=0
# jump=-10

# while True:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             sys.exit()

#     keys=pygame.key.get_pressed()        
#     if keys[pygame.k_SPACE] and dino.bottom >= 190:
#         gravity =jump

#     gravity += 1    
#     dino.y += gravity

#     if dino.bottom >= 190:
#         dino.bottom =190
#         gravity = 0

#     screen.fill((255,255,255))    
#     pygame.draw.rect(screen,(0,0,0),dino)
#     pygame.draw.line(screen,(0,0,0),(0,190),(600,190),2)
#     pygame.display.update()
#     clock.tick(30)



# import pygame
# print(pygame.ver)




import  time
import random 
import os
score=0
dino_y=0
jumping=False
ground =0
obstacle_x=20

def clear():
    os.system('cls' if os.name=='nt' else 'clear')

print("press enter to jump.survive as long as you can!")
time.sleep(2)

while True:
    clear()
    #draw dino
    dino_line =""*5+("🦕" if dino_y ==0 else"🦕")
    obstacle_line = " " * obstacle_x + "🌵"
    print("\n" * (1 if dino_y == 0 else 0) + dino_line)
    print("_"*30)
    print(obstacle_line)
    
    #check colision
    if obstacle_x ==5 and dino_y ==0:
        print("\n💀 game over! score:",score)
        break

    #Move obstacle
    obstacle_x -= 1
    if obstacle_x < 0:
        obstacle_x = random.randint(15,25)
        score += 1

    #Handle jump
    if not jumping and input() == "":
        jumping = True
        dino_y = 1
    elif jumping:
        dino_y = 0
        jumping =False

    time.sleep(0.1)    

