import pygame,pyautogui,random
#pygame.init()
pygame.font.init()
pygame.mixer.init()
WIDTH,HEIGHT=pyautogui.size()

warzone=pygame.display.set_mode((WIDTH-100,HEIGHT-100))
pygame.display.set_caption("Naruto")
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Naruto.webp")
        self.image = pygame.transform.scale(self.image,(300,300))
        self.rect = self.image.get_rect()
    
    def update(self, pressed_keys):
        if pressed_keys[pygame.K_UP]:
            self.rect.move_ip(0, -5)
        if pressed_keys[pygame.K_DOWN]:
            self.rect.move_ip(0, 5)
        if pressed_keys[pygame.K_LEFT]:
            self.rect.move_ip(5, 0)
        if pressed_keys[pygame.K_RIGHT]:
            self.rect.move_ip(5, 0)
    
spritegroup=pygame.sprite.Group()
pen=Player()
spritegroup.add(pen)
while True:
    spritegroup.draw(warzone)
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()
    pygame.display.update()