import pygame


class Button:
    def __init__(self, x, y, w, h, text):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.text = text
        # Rect handles the position and size for collision
        # original code uses rectMode(CENTER)
        self.rect = pygame.Rect(0, 0, self.w, self.h)
        self.rect.center = (self.x, self.y)

        # Load a font for the button text
        self.font = pygame.font.SysFont("agencyfb", 22)

    def collide(self, mouse_x, mouse_y):
        """Check if the mouse coordinates are inside the button area"""
        return self.rect.collidepoint(mouse_x, mouse_y)

    def show(self, screen):
        """Draw the button and its text to the screen"""
        # Draw the main button rectangle (White fill, Black border)
        pygame.draw.rect(screen, (255, 255, 255), self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 1)  # 1 pixel border

        # Render and center the text
        text_surface = self.font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=(self.x, self.y - 3))
        screen.blit(text_surface, text_rect)