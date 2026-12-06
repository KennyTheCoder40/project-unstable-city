import sys
import pygame
import gif_pygame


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
            player.direction(screen)   
        
        elif keys[pygame.K_RIGHT]:
            city_bg.move(pygame.Vector2(1, 0))
            if city_bg.pos.x > 0:
                city_bg.pos.x = 0
            player.direction(screen)
        
        city_bg.draw(screen) 
        player.draw(screen)
        pygame.display.flip()
        clock.tick(60)


class PlayerSprite(pygame.sprite.Sprite):
    def __init__(self, pos=(0,0),
                 idle_path="graphics/player/playerIdle.gif"):
        left_paths = ["graphics/player/frames/playerLeft_00.png",
                           "graphics/player/frames/playerLeft_01.png"]
        right_paths = ["graphics/player/frames/playerRight_00.png",
                            "graphics/player/frames/playerRight_01.png"]
        
        self.pos = pygame.Vector2(pos)
        self.idle = gif_pygame.load(idle_path)
        self.left = [pygame.image.load(l_img).convert_alpha() 
                     for l_img in left_paths]
        self.right = [pygame.image.load(r_img).convert_alpha()
                      for r_img in right_paths]
        self.current_frame = 0
        self.animation_speed = 0.15

    def animate(self, dir):
        self.current_frame += self.animation_speed
        if self.current_frame >= len(dir):
            self.current_frame = 0

    def direction(self, screen):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT]:
           self.animate(self.left)
        
        elif keys[pygame.K_RIGHT]:
            self.animate(self.right)

    def draw(self, screen):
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
