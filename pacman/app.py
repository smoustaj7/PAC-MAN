from .render.backend import WindowBackend
from pygame import error as PyGameExitError, KEYDOWN, QUIT, K_ESCAPE


class App:
    def __init__(self):
        self.window = WindowBackend()

    def run(self):
        try:
            self.window.open(1500, 900, "Pac-Man")
            while self.window.is_open:
                events = self.window.poll()
                for event in events:
                    if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                        self.window.is_open = False
                self.window.clear()
                self.window.present()
        except PyGameExitError:
            print("Game closed")
        finally:
            self.window.close()


if __name__ == "__main__":
    app = App()
    app.run()