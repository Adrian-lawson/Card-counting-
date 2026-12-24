import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


class Button:
    def __init__(self, pos, text, callback=None, font_size=25,
                 text_color=(0,0,0), fill_color=(144, 238, 144),
                 border_color=(0,0,0), border_width=2, padding=(12, 7)):
        self.pos = pos                
        self.callback = callback    
        self.text = text
        self.font = pygame.font.Font(None, font_size)
        self.text_color = text_color
        self.fill_color = fill_color
        self.border_color = border_color
        self.border_width = border_width
        self.padding = padding

        self.animating = False
        self.expanding = True
        self.scale_factor = 1.0
        self.scale_speed = 0.1

        self.image = self._build_image()

    def _build_image(self):
        label = self.font.render(self.text, True, self.text_color)
        width = label.get_width() + self.padding[0] * 2
        height = label.get_height() + self.padding[1] * 2

        surf = pygame.Surface((width, height), pygame.SRCALPHA)
        rect = surf.get_rect()
        pygame.draw.rect(surf, self.fill_color, rect, border_radius=10)
        pygame.draw.rect(surf, self.border_color, rect,
                         width=self.border_width, border_radius=10)
        surf.blit(label, label.get_rect(center=rect.center))
        return surf

    def set_text(self, new_text):
        self.text = new_text
        self.image = self._build_image()

    def handle_event(self, event):
        if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
                and self.check_click(event.pos)):
            self.animating = True

    def update(self):
        if self.animating:
            if self.expanding:
                self.scale_factor += self.scale_speed
                if self.scale_factor >= 1.35:
                    self.expanding = False
            else:
                self.scale_factor -= self.scale_speed
                if self.scale_factor <= 1.0:
                    self.scale_factor = 1.0
                    self.animating = False
                    self.expanding = True
                    if self.callback:
                        self.callback()

    def render(self, screen):
        w, h = self.image.get_size()
        scaled_img = pygame.transform.smoothscale(
            self.image, (int(w * self.scale_factor), int(h * self.scale_factor)))
        screen.blit(scaled_img, scaled_img.get_rect(center=self.pos))

    def check_click(self, mouse_pos):
        rect = self.image.get_rect(center=self.pos)
        return rect.collidepoint(mouse_pos)