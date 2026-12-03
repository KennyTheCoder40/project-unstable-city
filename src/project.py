import os
import sys
import glob
import pygame
from PIL import Image

# The code I implemented also does not give me what I want.
# There is a installable library out there called gif-pygame.
# This allows me to load animated image files.
# I'll give it a try and see what happens.


WIDTH = 640
HEIGHT = 480


def main():
   pygame.init()
   clock = pygame.time.Clock()
   screen = pygame.display.set_mode((WIDTH, HEIGHT))
   pygame.display.set_caption("Unstable City")
   
   try:
       make_gif("Idle", 40)
   except FileExistsError:
       pass
       
   
   city_bg = CityBackground()
   player = PlayerSprite((WIDTH//3, HEIGHT//2), 
                         sprite_path="graphics/player/playerIdle.gif")

   while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
               pygame.quit()
               sys.exit()

            keys = pygame.key.get_pressed()
            # Based on the pressed keys, character becomes animated
            # TODO: Implement character animation function

            if keys[pygame.K_LEFT]:
                city_bg.move(pygame.Vector2(-1, 0))
            
            elif keys[pygame.K_RIGHT]:
                city_bg.move(pygame.Vector2(1, 0))
        
        city_bg.draw(screen)
        player.draw(screen)
        pygame.display.flip()
        clock.tick(60)


def make_gif(folder_path, TPF):
    """Creates a gif from given images in folder path.
    
    This function looks into a folder path and creates a gif file based on
    the images inside. These gifs will be implemented in player's sprite
    path & change based on user input.
    
    :param folder_path: Path to the folder containing the player animation
                        images.
    :type folder_path: str

    :param: TPF: Time per frame (TPF) of generated gif in milliseconds. This 
                    determines the gif's duration.
    :type TPF: int

    :return: None. The function saves gif into folder_path if one does not 
                already exist.
    :rtype: None.
    """
    frame_seq = glob.glob(os.path.join(folder_path, "*.png"))
    frame_seq.sort()

    frames = [Image.open(img) for img in frame_seq]
    frames[0].save(f"player{folder_path}.gif", save_all=True, 
                   append_images=frames[1:], duration=TPF, loop=0)


class PlayerSprite():

    def __init__(self, pos=(0,0), 
                 sprite_path="graphics/player/playerIdle.gif"):
        self.pos = pygame.Vector2(pos)
        self.image = pygame.image.load(sprite_path).convert_alpha()

    def draw(self, screen):
        screen.blit(self.image, self.pos)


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
