import pygame

WIDTH = 700
HEIGHT = 700

states_coordinates = {'Amazonas': (116, 107),'Pará':(228, 109), 'Acre':(38,148),'Amapá':(242,42),'Roraima': (138,41), 'Rondônia': (122,166),'Mato Grosso': (202,196), 'Mato Grosso do Sul':(205,273), 'Goiás': (258,232), 'Tocantins': (271,170), 'Minas gerais': (317,246), 'Distrito federal':(280,226),'Bahia':(350,190),'Sergipe':(386,172),'Alagoas':(397,162),'Ceará':(365,113),'Piauí':(335,135),'Maranhão':(302,109),'Paraíba':(402,134),'Pernambuco':(403,147),'Rio Grande do Norte':(398,118),'Espírito Santo':(355,264),'Rio de Janeiro':(340,291),'São Paulo':(259,294),'Paraná':(244,314), 'Santa catarina': (256,348), 'Rio grande do sul': (233,379)}
list_of_states = list(states_coordinates.keys())
screen = pygame.display.set_mode((WIDTH,HEIGHT)) #creates the window
raio = 3 #radius of the circle
background_color = (195,235,242) #light blue background

def show_instructions():
    '''
    Shows text at the corner of the page briefly explaining the game
    '''
    
    black = (0,0,0)
    pygame.font.init()

    font = pygame.font.Font('freesansbold.ttf',16)
    
    text = font.render("Let's check your knowledge of Brazilian states!\nClick on the circle for the State on screen.\nYou have three chances to get it right.\nGood luck!", True, black, background_color)
    text_rectangle = text.get_rect()
    text_rectangle.center = (200, HEIGHT - 150)
    screen.blit(text,text_rectangle)

    pygame.display.flip()
    pygame.font.quit()
    

def set_background():
    '''
    Sets the background window, color and draws the circles on the right spot
    Shows intructions
    '''
    
    #steps
    # set background
    pygame.init()
   
    circle_color = (255,255,255) #white circles
    outline_color = (0,0,0) #black outline
    
    pygame.display.set_caption('Guess the State!')#gives the window a name
    screen.fill(background_color)#changes the color to white

    #map
    #load the image    
    bg_image = pygame.image.load('mapa_brasil.png')
    #blit - draws the image
    screen.blit(bg_image,(0,0))

    #draw the circles
    for item in states_coordinates:
        pygame.draw.circle(screen,circle_color,states_coordinates[item],raio)
        #how to give the circle a black outline?
        pygame.draw.circle(screen,outline_color,states_coordinates[item],raio+1, 1)   


    # instructions ---- can be done later, after the game works
    show_instructions()

    pygame.display.flip() #this shows the work on screen