import pygame
import random
import background

WIDTH = 700
HEIGHT = 700

states_coordinates = {'Amazonas': (116, 107),'Pará':(228, 109), 'Acre':(38,148),'Amapá':(242,42),'Roraima': (138,41), 'Rondônia': (122,166),'Mato Grosso': (202,196), 'Mato Grosso do Sul':(205,273), 'Goiás': (258,232), 'Tocantins': (271,170), 'Minas gerais': (317,246), 'Distrito federal':(280,226),'Bahia':(350,190),'Sergipe':(386,172),'Alagoas':(397,162),'Ceará':(365,113),'Piauí':(335,135),'Maranhão':(302,109),'Paraíba':(402,134),'Pernambuco':(403,147),'Rio Grande do Norte':(398,118),'Espírito Santo':(355,264),'Rio de Janeiro':(340,291),'São Paulo':(259,294),'Paraná':(244,314), 'Santa catarina': (256,348), 'Rio grande do sul': (233,379)}
list_of_states = list(states_coordinates.keys())
screen = pygame.display.set_mode((WIDTH,HEIGHT)) #creates the window
raio = 3 #radius of the circle
background_color = (195,235,242) #light blue background

def show_instructions():
    black = (0,0,0)
    pygame.font.init()

    font = pygame.font.Font('freesansbold.ttf',15)
    
    text = font.render("Click on the circle for the State on screen.\nYou have three chances to get it right.\nGood luck!", True, black, background_color)
    text_rectangle = text.get_rect()
    text_rectangle.center = (160, HEIGHT - 200)
    screen.blit(text,text_rectangle)

    pygame.display.flip()
    pygame.font.quit()
    pass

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


def choose_state():

    state = random.choice(list_of_states)
    print(state)
    list_of_states.remove(state)
    return state
    
    
#how to display it on screen?
def display_state(state_name):
    '''
    Displays the name of the state to guess on screen
    At first, it draws a blank rectangle to 'erase' the previous state 
    Then, it draws a rectangle with text on top of it
    '''
    #"erase" the previous state by drawing a rectangle with the background color
    pygame.draw.rect(screen,background_color, [WIDTH - 280, 50, 300, 200])
    
    text_color = (0,0,0)
    back_text_color = (200,200,200)
    
    pygame.font.init()# do I need that?
    
    font = pygame.font.Font('freesansbold.ttf',24) #free pygame font
    text = font.render(state_name, True, text_color, back_text_color)
    text_rectangle = text.get_rect()
    text_rectangle.center = (WIDTH - 150, 100)
    screen.blit(text,text_rectangle)
    
    pygame.display.flip()#updates the screen
    pygame.font.quit()#do I need that?

    
def check_click(state):
    '''
    It waits for the user to click somewhere
    and compares the coordinates of that click with the coordinates of the state on the dictionary
    Returns a boolean
    '''
    #returns a boolean
    #first, it waits for the user to click somewhere - wait function pygame
    while True: #why does it only work w/ a loop(?)
        event = pygame.event.wait() #waits for an event
        if event.type == pygame.QUIT:
            pygame.quit()
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse = pygame.mouse.get_pos() #once clicked, gets the position of the mouse click
            print(mouse) #this is just for debugging rn

            #Now, it compares to the coordinates - WHY DO SOME STATES NOT WORK?
            if (states_coordinates[state][0]) - (raio) <= mouse[0] <= (states_coordinates[state][0]) + (raio) and (states_coordinates[state][1]) - (raio) <= mouse[1] <= (states_coordinates[state][0]) + (raio):
                print('this logic works')
                return True
            else:
                return False
    
def fill_circle(points, dict, word):
    '''
    After checking the click, depending on which try the user 
    got the answer, or if they got it wrong, 
    it fills the circle a certain color

    1st attempt - green
    2nd attempt - yellow
    3rd attempt - orange
    Did not get it right - red
    '''

    green = (144,238,144)
    yellow = (255,219,88)
    red = (255,128,128)
    orange = (255,213,128)
    if points == 3:
        pygame.draw.circle(screen,green,dict[word],raio)
    elif points == 2:
        pygame.draw.circle(screen,yellow,dict[word],raio)
    elif points == 1:
        pygame.draw.circle(screen,orange,dict[word],raio)
    else:
        pygame.draw.circle(screen,red,dict[word],raio)

def show_results():
    pass

def main():
    #steps
    # set background
    set_background()
    #"Click on _______" - name of a random state
    text_color = (0,0,0)
    back_text_color = (200,200,200)
    
    pygame.font.init()

    font = pygame.font.Font('freesansbold.ttf',24)
    
    text = font.render("Click on:", True, text_color, back_text_color)
    text_rectangle = text.get_rect()
    
    text_rectangle.center = (WIDTH - 150, 20)
    
    screen.blit(text,text_rectangle)
    pygame.display.flip()
    pygame.font.quit()

    #score - initially to zero
    score = 0

    running = True
    while running: #this makes the window not close immediately
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        #game loop        
        for i in range(27): 
            points_turn = 3 #max of points resets every turn, is equal to the number of tries.
            guess = False   
            
            if list_of_states != []:    
                state_to_guess = choose_state()
                display_state(state_to_guess)
                while not guess and points_turn > 0:
                    guess = check_click(state_to_guess)
                    if guess == True:
                        score += points_turn
                        fill_circle(points_turn,states_coordinates,state_to_guess)
                        break
                    else:
                    #if the user gets it right on the first try - 3 points
                    #second try - 2 points
                    #third try - 1 point
                        points_turn -= 1
                        fill_circle(points_turn,states_coordinates,state_to_guess)
                        continue
        final_percentage = (score/78)*100                
        
    

if __name__ == "__main__":
    main()
