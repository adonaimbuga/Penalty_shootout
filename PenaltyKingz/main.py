import pygame
import settings
import pitch
import ball
import goalkeeper
import random
import asyncio


#initialize game
async def main():
    pygame.init()
    screen = pygame.display.set_mode(
        (settings.screen_width, settings.screen_height)
    )
    pygame.display.set_caption(settings.title)
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    big_font = pygame.font.Font(None, 64)

    football = ball.Ball()
    keeper = goalkeeper.Goalkeeper()

    directions = {
        pygame.K_a: ("left", 320),
        pygame.K_d: ("right", 480),
        pygame.K_s: ("center", 400),
    }
    goals = 0
    shots = 0
    max_shots = 5

    running = True
    shot_in_progress = False
    keeper_in_direction = "center"
    message = "Choose your shot: A - LEFT, S - CENTER, D - RIGHT"
    finished = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                # restart the match
                if event.key == pygame.K_r:
                    goals = 0
                    shots = 0
                    football.reset()
                    keeper = goalkeeper.Goalkeeper()
                    shot_in_progress = False
                    finished = False
                    message = "Choose your shot: A - LEFT, S - CENTER, D - RIGHT"
                elif event.key in directions and not shot_in_progress and not finished:
                    direction, target_x = directions[event.key]
                    football.reset()
                    keeper_direction = keeper.choose_direction()
                    football.shoot(target_x, 75, 12)
                    shot_in_progress = True
                    message = "SHOT TAKEN!"
        # update ball movement
        football.update()
        # check the result when the ball stops
        if shot_in_progress and not football.moving:
            if direction == keeper_direction:
                message = "SAVED! The goalkeeper got it"
            else:
                goals += 1
                message = "GOAL! Beautiful finish"
            shots += 1
            shot_in_progress = False
            if shots == max_shots:
                finished = True
        # draw everything
        pitch.draw_pitch(screen)
        keeper.draw(screen)
        football.draw(screen)
        # scoreboard
        score_text = font.render(
            f"GOALS: {goals} / {max_shots}   SHOTS: {shots}",
            True,
            settings.screen_color["Gold"]
        )
        screen.blit(score_text, (25, 15))
        # game message
        message_text = font.render(
            message,
            True,
            settings.screen_color["Charcoal"]
        )
        screen.blit(message_text, (25, 550))
        # end screen
        if finished:
            result = big_font.render(
                f"FINAL SCORE: {goals}/5",
                True,
                settings.screen_color["Gold"]
            )
            screen.blit(result, (230, 280))
            restart_text = font.render(
                "PRESS R TO PLAY AGAIN",
                True,
                settings.screen_color["Crimson red"]
            )
            screen.blit(restart_text, (270, 340))
        pygame.display.flip()
        clock.tick(settings.fps)
        await asyncio.sleep(0)
    pygame.quit()
asyncio.run(main())