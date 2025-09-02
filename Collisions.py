
import Player_
import Button_


def check_collision(player, button):
    """Check if the player collides with a button and can stand on it"""
    if player.rect.colliderect(button.rect):
        if button.id=="Start":

            # Only allow standing if falling down
            if not player.on_ground:
                button.add_question_mark(player.rect.centerx)
            if player.vel_y > 0:

                player.rect.bottom = button.rect.top+1  # Set player on top of button
                player.vel_y = 0
                player.on_ground = True


        elif button.id=="Exit":
            player.bounce(32)

        elif button.id == "next_level":
            player.bounce(20)
        return True

    return False
