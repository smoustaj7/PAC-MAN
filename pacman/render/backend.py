"""The only module that uses pygame."""

import pygame


class BackendError(Exception):
    """Custom exception for backend errors."""


class WindowBackend:
    """Small wrapper around pygame: window, input and drawing."""

    def __init__(self) -> None:
        """Start pygame and create the clock."""
        pygame.init()
        self.screen: pygame.Surface
        self.is_open = False
        self.clock = pygame.time.Clock()

    def open(self, width: int, height: int, title: str) -> None:
        """Open the window, or raise BackendError if it can't open."""
        try:
            self.screen = pygame.display.set_mode((width, height))
            pygame.display.set_caption(title)
            self.is_open = True
        except pygame.error as e:
            raise BackendError(f"Failed to open window: {e}") from e

    def poll(self) -> list[str]:
        """Return what happened since the last call, such as "quit"."""
        events = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                events.append("quit")
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                events.append("escape")
        return events

    def clear(self) -> None:
        """Fill the screen with black."""
        self.screen.fill((0, 0, 0))

    def present(self) -> None:
        """Show the frame and limit the speed to 60 per second."""
        pygame.display.flip()
        self.clock.tick(60)

    def close(self) -> None:
        """Close the window and stop pygame."""
        pygame.quit()
