import pygame
import Constants




# Player class
class Player:
    def __init__(self, x, y, size, speed):
        self.rect = pygame.Rect(x, y, size, size)
        self.color = Constants.PLAYER_COLOR
        self.speed = speed
        self.jumping = False
        self.vel_y = 0  # Vertical velocity
        self.on_ground = False

    def move(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        if (keys[pygame.K_SPACE] or keys[pygame.K_w]) and self.on_ground:
            self.vel_y = -15  # Jump force
            self.on_ground = False
            self.jumping = True

    def bounce(self, strength):
        """Make the player bounce upwards."""
        self.vel_y = -strength  # Give an upward velocity
        self.on_ground = False  # Player is in the air
        self.jumping = True

    def falling(self):

        if not self.on_ground:
            self.vel_y += 1
            self.rect.y += self.vel_y
            if self.vel_y >=10:
                self.vel_y =10


    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

    def actions(self,keys,screen):
        self.move(keys)
        self.falling()
        self.draw(screen)
        if self.on_ground:
            self.jumping=False
