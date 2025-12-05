import pygame

class Button:
    def __init__(self, ai_game, msg):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings

        # Button rectangle
        self.rect = pygame.Rect(0, 0, self.settings.button_w, self.settings.button_h)
        self.rect.center = self.screen_rect.center

        # Load font (fallback if missing)
        try:
            self.font = pygame.font.Font(str(self.settings.font_file), self.settings.button_font_size)
        except:
            self.font = pygame.font.SysFont(None, self.settings.button_font_size)

        # Render the text
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        self.msg_image = self.font.render(msg, True, self.settings.text_color)
        self.msg_rect = self.msg_image.get_rect()
        self.msg_rect.center = self.rect.center

    def draw_button(self):
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_rect)

    def check_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)
