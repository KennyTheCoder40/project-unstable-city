import sys
import pygame
import gif_pygame

# I'm taking a look at code for pygame.time.get_ticks.
# It lets me alternate between two images based on a list.
# The animation looks good. The question is: 
# Do I implement it within the class or with a custom function?


WIDTH = 800
HEIGHT = 600


def main():
   pygame.init()
   clock = pygame.time.Clock()
   screen = pygame.display.set_mode((WIDTH, HEIGHT))
   pygame.display.set_caption("Unstable City")

   city_bg = CityBackground()
   bg_width = city_bg.image.get_width()
   min_x = WIDTH - bg_width
   player = PlayerSprite((WIDTH//3, HEIGHT/1.75))
  
   while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
               pygame.quit()
               sys.exit()

            keys = pygame.key.get_pressed()
            pygame.key.set_repeat(10, 80)
            
            if keys[pygame.K_LSHIFT]:
                city_bg = CityBackground(
                    sprite_path="graphics/ruinedCity.png")
            
            elif keys[pygame.K_RSHIFT]:
                city_bg = CityBackground(
                    sprite_path="graphics/cityBackground.png")
            
            elif keys[pygame.K_LEFT]:
                city_bg.move(pygame.Vector2(-1, 0))
                if city_bg.pos.x < min_x:
                    city_bg.pos.x = min_x
                
                player.direction()   
            
            elif keys[pygame.K_RIGHT]:
                city_bg.move(pygame.Vector2(1, 0))
                if city_bg.pos.x > 0:
                    city_bg.pos.x = 0
                
                player.direction()
        
        city_bg.draw(screen) 
        player.drawGif(screen)
        pygame.display.flip()
        clock.tick(60)


class PlayerSprite(pygame.sprite.Sprite):
    def __init__(self, pos=(0,0),
                 idle_path="graphics/player/playerIdle.gif"):
        img1_path = "graphics/player/frames/playerLeft_00.png"
        img2_path = "graphics/player/frames/playerLeft_01.png"
        img3_path = "graphics/player/frames/playerRight_00.png"
        img4_path = "graphics/player/frames/playerRight_01.png"
        
        self.pos = pygame.Vector2(pos)
        self.idle = gif_pygame.load(idle_path)
        self.left = [pygame.image.load(img1_path).convert_alpha(),
                     pygame.image.load(img2_path).convert_alpha()]
        self.right = [pygame.image.load(img3_path).convert_alpha(),
                      pygame.image.load(img4_path).convert_alpha()]
        self.current_frame = 0
        self.animation_speed = 15

    def animate(self, dir):
        self.current_frame += self.animation_speed
        if self.current_frame >= len(dir):
            self.current_frame = 0

    def direction(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT]:
            self.animate(self.left)
        
        elif keys[pygame.K_RIGHT]:
            self.animate(self.right)

    def drawGif(self, screen):
        screen.blit(self.idle.blit_ready(), self.pos)


class CityBackground():

    def __init__(self, pos=(0,0), 
                 sprite_path="graphics/cityBackground.png"):
        self.pos = pygame.Vector2(pos)
        self.speed = 10.0
        self.image = pygame.image.load(sprite_path).convert_alpha()

    def draw(self, screen):
        screen.blit(self.image, self.pos)

    def move(self, dir):
        self.pos = self.pos + (dir * self.speed)


if __name__ == "__main__":
    main()
