import pygame


def main() -> None:
    pygame.init()

    width, height = 1000, 700  # At least 800x600.
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("ShadowX's Game Window")

    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 56, bold=True)
    name_surface = font.render("FRU CHI EHUD NEBA", True, (254, 231, 21))
    name_rect = name_surface.get_rect(center=(width // 2, height // 2))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((16, 24, 32))
        screen.blit(name_surface, name_rect)  # Bonus: draw your name as text.
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
