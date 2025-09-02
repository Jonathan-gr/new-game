import Button_

import pygame
import Constants
import Player_
import Levels
import Collisions
from Collisions import check_collision

FIRST_CLICK = True


# Initialize pygame
pygame.init()

player = Player_.Player(50, 10, 25, 4)
# Create buttons



# Main loop
running = True
bg_color = [20, 20, 20]
color_step = 1

# Track current level
current_level = "level_1"
buttons = Button_.create_buttons(current_level)

while running:
    Constants.screen.fill(bg_color)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Check button clicks
        for button in buttons:
            if button.check_click(event, FIRST_CLICK):

                if button.id == "Start" and current_level=="main_menu":

                    player = Player_.Player(600, 10, 25, 4)
                    buttons = Button_.create_buttons(current_level)

                if button.id == "Restart":
                    player = Player_.Player(560, 10, 25, 4)
                    current_level = "main_menu"
                    Constants.move_next = 0
                    buttons = Button_.create_buttons(current_level)


    falling = True  # Assume falling
    level_changed = False

    # Check button collisions before drawing
    for button in buttons:
        if check_collision(player, button):
            if button.id == "Start":
                falling = False
            elif button.id == "Exit":
                current_level = "level_1"
                buttons = Button_.create_buttons(current_level)
            elif button.id == "next_level":
                current_level = "level_3"
                if player.rect.x + player.rect.width / 2 < button.x + button.width / 2:
                    Constants.move_next += -10  # Player landed on the left
                else:
                    Constants.move_next += 10  # Player landed on the right
                level_changed = True
        button.draw(Constants.screen)

    if level_changed:

        buttons = Button_.create_buttons(current_level,"next", Constants.move_next)

    # Update player state after checking collisions
    player.on_ground = not falling



    # Update player if in a game level
    if player:
        keys = pygame.key.get_pressed()
        player.actions(keys, Constants.screen)

    pygame.display.flip()
    pygame.time.delay(16)




pygame.quit()
