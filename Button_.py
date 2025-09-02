import pygame
import Constants
import Levels
pygame.init()
# Button class
class Button:
    def __init__(self, id,text, x, y, width, height, color, hover_color, action=None):
        self.id = id
        self.text = text
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.hover_color = hover_color
        self.action = action

    def add_question_mark(self, player_x):
        """Adds a '?' to the left or right depending on where the player lands."""
        button_midpoint = self.rect.centerx  # Midpoint of the button
        question_width = 22  # Width added per "?"

        if player_x >= button_midpoint:
            self.text += "?"
            self.width += question_width  # Expand right
        else:
            self.text = "?" + self.text
            self.x -= question_width  # Shift left
            self.width += question_width  # Expand left

        # Update button rectangle size
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        current_color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color
        pygame.draw.rect(screen, current_color, self.rect, border_radius=10)

        text_surf = Constants.font.render(self.text, True, Constants.WHITE)
        text_rect = text_surf.get_rect(midleft=(self.rect.left + 10, self.rect.centery))
        screen.blit(text_surf, text_rect)

    def check_click(self, event,FIRST_CLICK=False):

        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
                return True
        return False


def create_buttons(level_name, move_button_id=None, x_offset=0):
    """Creates button objects based on the current level layout."""
    buttons = []
    for button_data in Levels.LEVEL_BUTTONS.get(level_name, []):
        # Apply x_offset only if button ID matches move_button_id
        new_x = button_data["x"] + (x_offset if button_data["id"] == move_button_id else 0)

        button = Button(
            button_data["id"],
            button_data["text"],
            new_x, button_data["y"],
            button_data["width"], button_data["height"],
            Constants.BLUE, Constants.DARK_GRAY,
            getattr(Button, button_data["action"], None)  # Get function dynamically
        )
        buttons.append(button)
    return buttons


# Button actions
def start_game():

    print("Starting game...")





def quit_game():
    pygame.quit()
    exit()