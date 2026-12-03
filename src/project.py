import os
import sys
from itertools import cycle
import pygame


WIDTH = 640
HEIGHT = 480


def main():
   pygame.init()
   clock = pygame.time.Clock()
   screen = pygame.display.set_mode((WIDTH, HEIGHT))
   pygame.display.set_caption("Unstable City")

   city_bg = CityBackground()
   player = PlayerSprite((WIDTH//3, HEIGHT//2), 
                        sprite_path="graphics/player/playerIdle_00.png")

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
                animate_player("graphics/player/right")
            
            elif keys[pygame.K_RIGHT]:
                city_bg.move(pygame.Vector2(1, 0))
                animate_player("graphics/player/left")
        
        city_bg.draw(screen)
        player.draw(screen)
        pygame.display.flip()
        clock.tick(60)


def animate_player(folder_path):
    """
    Converts folder path into list and cycles through the list.
    
    This function takes a given folder path and converts it into a list with
    the os library. Then, the list is cycled infintely using a while loop. 
    The loop breaks when the player lifts their key up.
    
    :param folder_path: Path to the folder containing the player animation
    images.
    :type folder_path: str

    :return: A boolean deciding whether or not the player is animated. 
    This value will be stored in a variable.
    :rtype: bool
    """
    status = False
    #keys = pygame.key.get_pressed()
    frame_list = os.listdir(folder_path)
    frame_list.sort()
    walk_loop = cycle(frame_list)

    if pygame.KEYDOWN: 
        status = True

    while status:
        if pygame.KEYUP:
            status = False
            break
        return walk_loop


class PlayerSprite():

    def __init__(self, pos=(0,0), 
                 sprite_path="graphics/player/playerIdle_00.png"):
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
