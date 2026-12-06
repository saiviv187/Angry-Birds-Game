#!/usr/bin/env python3
import pygame
from game import Game
def main():
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load("assets/sound/angrybirds.ogg") 
    pygame.mixer.music.play(-1)
    game = Game()
    game.run()
if __name__ == "__main__":
    main()  