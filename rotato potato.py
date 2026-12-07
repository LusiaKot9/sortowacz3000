import pygame


pygame.init()
WIDTH = 1532
HEIGHT = 784
radius_kolka = 20

screen = pygame.display.set_mode((WIDTH,HEIGHT),)

def draw_a_cicrle(screen,pos,nmr,colour = 'white'):
    pygame.draw.circle(screen,colour,(pos),radius_kolka)

class Koloko:
    def __init__(self,x,y,i,nmr,radius):
        self.pos = pygame.math.Vector2(x,y)
        self.i = i
        self.dest = pygame.math.Vector2(x,y)
        self.nmr = nmr
        self.radius = radius

    def draw(self,screen, colour='white'):
            pygame.draw.circle(screen, colour, self.pos,self.radius,)



koloko_1 = Koloko(WIDTH /2 - 35,HEIGHT/2,0,12,radius_kolka)
koloko_2 = Koloko(WIDTH /2 + 35,HEIGHT/2,1,21,radius_kolka)



zegarek = pygame.time.Clock()
# bobek_1 = True
# bobek_2 = True

vektor_obrotu = (koloko_1.pos - koloko_2.pos) / 2
sroka = koloko_2.pos + vektor_obrotu
stop_na_180 = 0
sns = 1# szybkość obrotu na klatę(wiem że nazwa nie ma sensu)

while True:


    screen.fill('black')
    # sleep(1)
    pygame.draw.circle(screen,'purple',sroka,5)
    koloko_1.pos = sroka - vektor_obrotu
    koloko_2.pos = sroka + vektor_obrotu
    if stop_na_180 < 180:
        vektor_obrotu = vektor_obrotu.rotate(sns)
        stop_na_180 += sns
    koloko_1.draw(screen)
    koloko_2.draw(screen,'red')
    print(vektor_obrotu)






    # print(zegarek.get_time())



    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and stop_na_180 == 180:
                stop_na_180 = 0
    zegarek.tick(60)
    pygame.display.update()
