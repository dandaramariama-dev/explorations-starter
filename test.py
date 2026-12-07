import random

WIDTH = 700
HEIGHT = 700
states_coordinates = {'amazonas': (116, 107),'para':(228, 109), 'acre':(39,150),'amapa':(242,42),'roraima': (138,41), 'rondonia': (122,166),'mato grosso': (202,196), 'mato grosso do sul':(205,273), 'goias': (258,232), 'tocantins': (271,170), 'minas gerais': (317,246), 'distrito federal':(280,226),'bahia':(350,190),'sergipe':(386,172),'alagoas':(397,162),'ceara':(365,113),'piaui':(335,135),'maranhao':(302,109),'paraiba':(402,134),'pernambuco':(403,147),'rio grande do norte':(398,118),'espirito santo':(355,264),'rio de janeiro':(340,291),'são paulo':(259,294),'paraná':(244,314), 'santa catarina': (256,348), 'rio grande do sul': (233,379)}
list_of_states = list(states_coordinates.keys())
for i in range (27):
    state = random.choice(list_of_states)
    print(state)
    list_of_states.remove(state)
print(list_of_states)