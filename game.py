from __future__ import annotations

import random

import pygame

from config import BACKGROUND_COLOR, FPS, HEIGHT, SEED, WIDTH
from entities import Shark
from viz.renderer import draw_shark


def main() -> None:
    random.seed(SEED)

    pygame.init()
    pygame.display.set_caption("Shark & Minnows")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    shark = Shark(x=WIDTH / 2, y=HEIGHT / 2)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        shark.update(dt)

        screen.fill(BACKGROUND_COLOR)
        draw_shark(screen, shark)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
