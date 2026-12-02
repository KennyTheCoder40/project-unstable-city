import sys


import pygame


def main():
    print("Welcome to the project! Let's get to work.")


class PlayerSprite():

    def __init__(self, pos=(0,0), 
                 sprite_path="graphics/player/playerIdle_00.png"):
        self.pos = pygame.Vector2(pos)
        self.image = pygame.image.load(sprite_path).convert_alpha

    def draw(self, screen):
        screen.blit(self.image, self.pos)



if __name__ == "__main__":
    main()
