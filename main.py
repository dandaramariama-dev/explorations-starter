import pygame
import graphics
import random
import time




WIDTH = 700
HEIGHT = 700
states_coordinates = {'amazonas': (116, 107),'para':(228, 109), 'acre':(39,150),'amapa':(242,42),'roraima': (138,41), 'rondonia': (122,166),'mato grosso': (202,196), 'mato grosso do sul':(205,273), 'goias': (258,232), 'tocantins': (271,170), 'minas gerais': (317,246), 'distrito federal':(280,226),'bahia':(350,190),'sergipe':(386,172),'alagoas':(397,162),'ceara':(365,113),'piaui':(335,135),'maranhao':(302,109),'paraiba':(402,134),'pernambuco':(403,147),'rio grande do norte':(398,118),'espirito santo':(355,264),'rio de janeiro':(340,291),'são paulo':(259,294),'paraná':(244,314), 'santa catarina': (256,348), 'rio grande do sul': (233,379)}



def set_background():

    #steps
    # set background
    pygame.init()
    background_color = (195,235,242) #light blue background
    circle_color = (255,255,255) #white circles
    outline_color = (0,0,0) #black outline
    
    screen = pygame.display.set_mode((WIDTH,HEIGHT)) #creates the window
    pygame.display.set_caption('Guess the State!')#gives the window a name
    screen.fill(background_color)#changes the color to white

    #map
    #load the image    
    bg_image = pygame.image.load('mapa_brasil.png')
    #blit - draws the image
    screen.blit(bg_image,(0,0))

    #draw the circles
    raio = 3
    for item in states_coordinates:
        pygame.draw.circle(screen,circle_color,states_coordinates[item],raio)
        #how to give the circle a black outline?
        pygame.draw.circle(screen,outline_color,states_coordinates[item],raio+1, 1)   

    # instructions + start button  ---- can be done later, after the game works

    

    pygame.display.flip() #this shows the work on screen

def display_state():
    pass
def check_click():
    #returns a boolean
    pass

def update_score():
    pass

def main():
    #steps
    # set background
    set_background()
    
    #score - initially to zero
            #out of (26*3)
    score = 0

   #this loop makes the window not close immediately
    running = True
    while running: 
        
      
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        
        #game loop
        for i in range(26): #number of turns - make it (len) or a while loop. make it better.
            guess = False
            points_turn = 3 #max of points resets every turn, is equal to the number of tries.
            #game skeleton
            display_state()
            while not guess or points_turn > 0:
                guess = check_click()
                if guess == True:
                    update_score(points_turn)
                    break
                else:
                    points_turn -= 1
                    continue
            
            
            #how to check if the person clicked on the circle - THIS WILL BE INSIDE THE check_click as sson as it works 
           
           
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                print(mouse)
                if 116-3 < mouse[0] < 116+3 and 107-3<mouse[1]<107+3:
                    print('this logic works')







    

    #steps
    # set background
    # map + circles
        #the circles start white
    # instructions + start button

    #score - initially to zero
        #out of (26*3)
    
    #user clicks start
    #"Click on _______" - name of a random state
        #if the user gets it right on the first try - 3 points
        #second try - 2 points
        #third try - 1 point
 
  
    

if __name__ == "__main__":
    main()