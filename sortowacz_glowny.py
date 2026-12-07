import pygame
import random

pygame.init()
WIDTH = 1532
HEIGHT = 784
FPS = 60
radius_kolka = 20
ile_cyfr = 10
screen = pygame.display.set_mode((WIDTH,HEIGHT),)
sort_order = 1# 1 to sortowanie rosnonco -1 to sortowanie malejąco



pygame.font.init()
font_I = pygame.font.Font(size = 20)
odstep_miedzy_kolkami = 10
szerokosc_wszystkiego = (odstep_miedzy_kolkami + radius_kolka*2)*ile_cyfr


class Koloko:
    def __init__(self,x,y,i,nmr,radius):
        self.pos = pygame.math.Vector2(x,y)
        self.i = i
        self.nmr = nmr
        self.radius = radius

    def draw(self,screen, colour='white'):
        pygame.draw.circle(screen, colour, self.pos,self.radius,)
        tekst_dla_leniwych(self.nmr,'red',screen,self.pos.x,self.pos.y-6,'middle')

    def __str__(self):
        return str(self.nmr)
    def __repr__(self):
        return self.__str__()

def arrow(screen,sort_order):
    pygame.draw.line(screen,'white',(WIDTH/2 - 30,50),(WIDTH/2 + 30,50),5)
    if sort_order == 1:
        pygame.draw.line(screen, 'white', (WIDTH / 2 + 30, 50), (WIDTH / 2 + 10, 30), 5)
        pygame.draw.line(screen, 'white', (WIDTH / 2 + 30, 50), (WIDTH / 2 + 10, 70), 5)
    if sort_order == -1:
        pygame.draw.line(screen, 'white', (WIDTH/2 - 30,50), (WIDTH / 2 - 10, 30), 5)
        pygame.draw.line(screen, 'white', (WIDTH/2 - 30,50), (WIDTH / 2 - 10, 70), 5)



lista_cyfr = []
for i in range(10):
    x = (WIDTH - szerokosc_wszystkiego) / 2 + i*(radius_kolka*2+odstep_miedzy_kolkami)
    y = HEIGHT / 2
    numenerek = random.randint(1, 1000)
    koloko = Koloko(x,y,i,numenerek,radius_kolka)
    lista_cyfr.append(koloko)

def tekst_dla_leniwych(zawartosc, kolor, screen,x,y,left_or_right = 'right'):#left_or_right to posision
    zawartosc_render = font_I.render(str(zawartosc), True, kolor)
    szerokosc_zawartosc = zawartosc_render.get_width()
    if left_or_right == 'right':
        screen.blit(zawartosc_render, (x - szerokosc_zawartosc, y))
    elif left_or_right == 'left':
        screen.blit(zawartosc_render, (x,y))
    elif left_or_right == 'middle':
        screen.blit(zawartosc_render, (x - szerokosc_zawartosc/2, y))
    else:
        error_render = font_I.render('error 404 not found', True, kolor)
        screen.blit(error_render,(x,y))

odstep_miedzy_kolkami = 10
szerokosc_wszystkiego = (odstep_miedzy_kolkami + radius_kolka*2)*len(lista_cyfr)
animacja = False
zegarek = pygame.time.Clock()
liczba_klatek = 0
purple_circle = pygame.Vector2()#for the lore
vect_obrotu = pygame.Vector2()
index_kolek = []
while True:

    screen.fill('black')
    arrow(screen, sort_order)

        #ziemnieok :)3
        #lock in ziemniak

    if animacja == True:
        liczba_klatek += 1
        vect_obrotu.rotate_ip(180/60)
        lista_cyfr[index_kolek[0]].pos = purple_circle + vect_obrotu
        lista_cyfr[index_kolek[1]].pos = purple_circle - vect_obrotu

        if liczba_klatek == 60:
            animacja = False
            liczba_klatek = 0
    else:
        for i in range(len(lista_cyfr)-1):
            if sort_order == 1:
                if lista_cyfr[i].nmr > lista_cyfr[i+1].nmr:
                    przenośnik = lista_cyfr[i]
                    lista_cyfr[i] = lista_cyfr[i+1]
                    lista_cyfr[i+1] = przenośnik
                    animacja = True
                    index_kolek = [i,i+1]
                    purple_circle = (lista_cyfr[i].pos + lista_cyfr[i+1].pos) / 2
                    vect_obrotu = (lista_cyfr[i].pos - lista_cyfr[i+1].pos) / 2
                    break#LusiaKot9! I AM CRASHIN OUT
                    # *LusiaKot9! left the chat*
            elif sort_order == -1:
                if lista_cyfr[i].nmr < lista_cyfr[i+1].nmr:
                    przenośnik = lista_cyfr[i]
                    lista_cyfr[i] = lista_cyfr[i+1]
                    lista_cyfr[i+1] = przenośnik
                    animacja = True
                    index_kolek = [i,i+1]
                    purple_circle = (lista_cyfr[i].pos + lista_cyfr[i+1].pos) / 2
                    vect_obrotu = (lista_cyfr[i].pos - lista_cyfr[i+1].pos) / 2
                    break
    for kko in lista_cyfr:
        kko.draw(screen)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                sort_order *= -1








    zegarek.tick(FPS)
    pygame.display.update()