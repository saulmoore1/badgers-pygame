import pygame

class Projectile(pygame.sprite.Sprite):
    def __init__(self, game, pos, direction, timer=0):
        self.game = game
        self.pos = list(pos)
        self.direction = direction
        self.timer = timer
        
        self.img = self.game.assets['bullet']
        self.mask = pygame.mask.from_surface(self.img)
    
