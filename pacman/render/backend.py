import pygame
import sys


class WindowBackend:
    def __init__(self):
        pygame.init()
        self.screen = None
        self.is_open = False
        self.clock = pygame.time.Clock()

    def open(self, width, height, title):
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.is_open = True

    def poll(self) -> list[pygame.event.Event]:
        return pygame.event.get()

    def clear(self):
        self.screen.fill((0, 0, 0))

    def present(self):
        pygame.display.flip()
        self.clock.tick(60)

    def close(self):
        pygame.quit()