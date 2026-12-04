# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load the main clickable cat, the Store logo, and the cat sound.
cat_img = pygame.transform.scale(pygame.image.load("cat.jpg"), (200, 200))


# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = cat_img.get_rect(center=(300, 150))


cat_sound = pygame.mixer.Sound("cat.mp3")
cat_sound.set_volume(0.7)

pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)  # Loop the music indefinitely
# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
cost = 100    # How much the next upgrade costs
upgrade_text = font.render(f"Upgrade: {cost}", True, (0, 0, 0))
upgrade_rect = upgrade_text.get_rect(topleft=(200, 460))

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Did the player click on the cat?
            if click_rect.collidepoint(event.pos):
                score = score + ppc          # Reward the player with ppc points
                cat_sound.play()              # Play the cat sound

            # Did the player click on the Upgrade text and have enough score?
            if upgrade_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost         # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                cost = int(cost * 1.5)       # The next upgrade costs 50 percent more

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((255, 255, 255))             # White. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    screen.blit(cat_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))

    # Update the upgrade text and rect position
    upgrade_text = font.render(f"Upgrade: {cost}", True, (0, 0, 0))
    upgrade_rect = upgrade_text.get_rect(topleft=(200, 460))
    screen.blit(upgrade_text, upgrade_rect)

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 5 -----