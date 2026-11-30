import pygame

class Button:
    def __init__(self, game, pos, size, colour=(100, 100, 100), cng_colour=None, 
                 func=None, text='', font='Ulong', font_size=20, font_colour=(0, 0, 0)):
        self.game = game
        self.pos = pos
        self.size = size
        self.colour = colour
        self.cng_colour = (cng_colour if cng_colour else colour)
        self.func = func
        self.text = text
        self.font = pygame.font.Font('data/font/'+font+'.ttf', font_size)
        self.font_colour = font_colour
        self.surf = pygame.Surface(size)
        self.rect = self.surf.get_rect(center=pos)
        self.text_surf = self.font.render(self.text, 1, self.font_colour)
        self.text_rect = self.text_surf.get_rect(center=[wh // 2 for wh in self.size])
        
        if len(self.colour) == 4:
            self.surf.set_alpha(self.colour[3])
        
    def mouseover(self):
        self.cur_colour = self.colour
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            self.cur_colour = self.cng_colour
        
    def draw(self, screen):
        self.mouseover()
        
        # TODO: button with rounded edges #rect: [left, top, width, height]  
        # pygame.draw.rect(self.screen, (100,100,100), rect, width=0, border_radius=20)
        self.surf.fill(self.cur_colour)
        self.surf.blit(self.text_surf, self.text_rect)
        self.game.screen.blit(self.surf, self.rect)
        
    def call_back(self, *args):
        if self.func:
            return self.func(*args)