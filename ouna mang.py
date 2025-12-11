import pygame, random, pygame_gui, time
pygame.init()
aken = pygame.display.set_mode([640,480])
manager = pygame_gui.UIManager([640,480])

elud = 3
punktid = 0

skoor = pygame_gui.elements.UITextBox("Punktid: "+str(punktid)+ "<BR>Elud: "+str(elud), pygame.Rect((0, 0), (100, 75)), manager)
nime_kast = pygame_gui.elements.UITextEntryLine(pygame.Rect((250,10), (200,40)), manager)
väljundi_kast = pygame_gui.elements.UITextBox("", pygame.Rect((480,0), (200,480)), manager)
väljundi_kast2 = pygame_gui.elements.UITextBox("Nimi", pygame.Rect((200,10), (50,40)), manager)
salvestus_nupp = pygame_gui.elements.UIButton(pygame.Rect((255, 70), (150, 75)), "Salvesta", manager)

f = open("edetabel.txt")
nimed = f.read()
f.close()
väljundi_kast.html_text = nimed
väljundi_kast.rebuild()

korvi_pilt = "korv.png"
õuna_pilt = "oun.png"
taust = pygame.image.load("taust.png")
pygame.mixer.music.load("taust.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.3)
püük = pygame.mixer.Sound("sees.wav")
mööda = pygame.mixer.Sound("maas.wav")
mäng_läbi = pygame.mixer.Sound("lopp.wav")

elud = 3
punktid = 0

class Korv:
    def __init__(self):
        self.x = 0
        self.y = 450
        self.kiirus_x = 0
        self.img = pygame.image.load(korvi_pilt)
        
    def muuda(self, td):
        self.x += self.kiirus_x *td
        if self.x > 640 - self.img.get_width() / 2:
            self.x = 640 - int(self.img.get_width() / 2)
        if self.x < 0 + self.img.get_width() / 2:
            self.x = 0 + int(self.img.get_width() / 2)
            
    def joonista(self, window):
        window.blit(self.img, [self.x - self.img.get_width() / 2, self.y - self.img.get_height() / 2])
        
class Õun:
    def __init__(self):
        self.x = random.randint(60, 590)
        self.y = 0
        self.kiirus_y = random.randint(1,2)
        self.img = pygame.image.load(õuna_pilt)
        
    def muuda(self, td):
        self.y += self.kiirus_y * td
        if(self.y > 480):
            self.uuesti()
            mööda.play()
            return 1
        else:
            return 0
    
    def põrge(self, püüdja):
        if self.y + self.img.get_height() / 2 > püüdja.y > self.y - self.img.get_height() and self.x + self.img.get_width() / 2 > püüdja.x > self.x - self.img.get_width() / 2:
            self.uuesti()
            püük.play()
            return 1
        else:
            return 0
    
    def uuesti(self):
        self.y = 0
        self.x = random.randint(60,590)
        self.kiirus_y = random.randint(1,2)
        
    def joonista(self, window):
        window.blit(self.img, [self.x - self.img.get_width() / 2, self.y - self.img.get_height() / 2])
        
korv = Korv()

õunad = [Õun() for _ in range(2)]

baaskiirus = 5
kell = pygame.time.Clock()

sisend = True
mäng_töötab = True

while sisend:
    dt = kell.tick()/1000
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            sisend = False
            mäng_töötab = False
        if e.type == pygame_gui.UI_BUTTON_PRESSED:
                if e.ui_element == salvestus_nupp:
                    salvestus_nupp.hide()
                    väljundi_kast.hide()
                    nime_kast.hide()
                    väljundi_kast2.hide()
                    sisend = False
                    if nime_kast.get_text() == "":
                        mäng_töötab = False
        manager.process_events(e)
    aken.fill([255,255,255])
    aken.blit(taust, [0, 0])
    manager.update(dt)
    manager.draw_ui(aken)
    pygame.display.flip()
        
while mäng_töötab:
    dt = kell.tick()/10
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            mäng_töötab = False        
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_RIGHT:
                korv.kiirus_x += baaskiirus
            if e.key == pygame.K_LEFT:
                korv.kiirus_x += -baaskiirus
        elif e.type == pygame.KEYUP:
            if e.key == pygame.K_LEFT:
                korv.kiirus_x -= -baaskiirus
            if e.key == pygame.K_RIGHT:
                korv.kiirus_x -= baaskiirus
        
    korv.muuda(dt)
    for õun in õunad:
        elud -= õun.muuda(dt)
        punktid += õun.põrge(korv)
    skoor.html_text = "Punkte "+str(punktid)+ "<BR>Elud:" + str(elud)
    skoor.rebuild()
    
    aken.fill([255,255,255])
    aken.blit(taust, [0,0])
    korv.joonista(aken)
    for õun in õunad:
        õun.joonista(aken)

    manager.update(dt)
    manager.draw_ui(aken)
    pygame.display.flip()

    if elud < 1:
        mäng_töötab = False
        pygame.mixer.music.stop()
        mäng_läbi.play()

        
if punktid != 0:
    f = open("edetabel.txt", "a")
    f.write(nime_kast.get_text() + ": " + str(punktid) + "<BR>")
    f.close()
f = open("edetabel.txt")
nimed = f.read()
f.close()
väljundi_kast.html_text = nimed
väljundi_kast.rebuild()
väljundi_kast.show()
manager.process_events(e)
manager.update(dt)
manager.draw_ui(aken)
pygame.display.flip()

lõpp = True
while lõpp:
    dt = kell.tick()/10
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            lõpp = False
            pygame.quit()