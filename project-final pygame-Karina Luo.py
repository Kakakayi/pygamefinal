# Your Title Here
# Author:
# Date:

import random

import pygame

# COLOURS - (R, G, B)
# CONSTANTS ALL HAVE CAPS FOR THEIR NAMES
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GREY = (128, 128, 128)
PERIWINKLE = (219, 112, 147)
TEAL = (0, 128, 128)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
WISTERIA = (238, 232, 249)
LIME = (0, 255, 0)
COLOURS = {
    "Pink": "#FFC2DD",
    "Green": "#A0CFA9",
    "Orange": "#F4D07B",
    "Blue": "#AAC6DA",
    "e": "#FAD6A5",
    "red": "#F88379",
    "salmon": "#FA8072",
    "lavender": "#B57EDC",
    "periwinkle": "#CCCCFF",
    "blue": "#89CFF0",
    "blue2": "#85B09A",
    "b": "#007BA7",
    "b2": "#8AB9F1",
    "b3": "#ADD8E6",
    "b4": "#CCCCFF",
    "b5": "#AFDBF5",
    "w": "#F5F5F5",
    "w2": "#E5E4E2",
    "wh": "#FFFDD0",
    "wh2": "#FFF8E7",
    "wh3": "#F0FFFF",
}
choices = [
    COLOURS["Pink"],
    COLOURS["Green"],
    COLOURS["Orange"],
    COLOURS["Blue"],
    COLOURS["e"],
    COLOURS["red"],
    COLOURS["salmon"],
    COLOURS["lavender"],
    COLOURS["periwinkle"],
    COLOURS["blue"],
    COLOURS["blue2"],
    COLOURS["b"],
    COLOURS["b2"],
    COLOURS["b3"],
    COLOURS["b4"],
    COLOURS["b5"],
    COLOURS["w"],
    COLOURS["w2"],
    COLOURS["wh"],
    COLOURS["wh2"],
    COLOURS["wh3"],
]


class Block(pygame.sprite.Sprite):
    def __init__(self, colour: pygame.Color, width: int, height: int):
        """A block of any colour"""
        super().__init__()

        # Visual representation of our image
        self.image = pygame.Surface((width, height))
        # change the colour of self.image
        self.image.fill(colour)

        # A Rect tells you two things:
        #   - how big the hitbox is (width, height)
        #   - where it is (x, y)
        self.rect = self.image.get_rect()
        self.rect.centerx = 100
        self.rect.centery = 100

        self.point_value = 1

    def level_up(self, val: int):
        """Incr point value"""
        self.point_value *= val


class Block2(pygame.sprite.Sprite):
    def __init__(self):
        """A block of any colour"""
        super().__init__()

        self.image_right = pygame.image.load("assets/money.png")
        self.image_right = pygame.transform.scale_by(self.image_right, 0.05)
        self.image_left = pygame.transform.flip(self.image_right, True, False)

        self.image = self.image_right
        self.rect = self.image.get_rect()

        # A Rect tells you two things:
        #   - how big the hitbox is (width, height)
        #   - where it is (x, y)
        self.rect = self.image.get_rect()
        self.rect.centerx = 100
        self.rect.centery = 100

        self.vel_x = 0
        self.vel_y = 0

        self.point_value = 20

    def update(self):
        # movement in the x- and y-axis
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

    def level_up(self, val: int):
        """Incr point value"""
        self.point_value *= val


class Mario(pygame.sprite.Sprite):
    def __init__(self):
        """The player"""
        super().__init__()

        # Right version of Mario and Left version
        self.image_right = pygame.image.load("assets/mario-snes.png")
        self.image_right = pygame.transform.scale_by(self.image_right, 0.5)
        self.image_left = pygame.transform.flip(self.image_right, True, False)

        self.image = self.image_right
        self.rect = self.image.get_rect()

        self.previous_x = 0  # help with direction
        self.health = 100
        self.points = 0

    def calc_damage(self, amt: int) -> int:
        """Decrease player health by amt
        Returns:
            Remaining health"""
        self.health -= amt
        return self.health

    def incr_score(self, amt: int) -> int:
        """Increases player score by amt
        Returns:
            Score"""
        self.points += amt
        return self.points

    def get_damage_percentage(self) -> float:
        return self.health / 100

    def update(self):
        """Update Mario's location based on the mouse pos
        Update Mario's image based on where he's going"""
        self.rect.center = pygame.mouse.get_pos()

        # If Mario's previous x less than current x
        #   Then Mario is facing Right
        # If Mario's previous x is greater than current x
        #   Then Mario is facing Left
        if self.previous_x < self.rect.x:
            self.image = self.image_right
        elif self.previous_x > self.rect.x:
            self.image = self.image_left

        self.previous_x = self.rect.x


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets/goomba-nes.png")
        self.rect = self.image.get_rect()

        self.vel_x = 0
        self.vel_y = 0

        self.damage = 1

    def update(self):
        # movement in the x- and y-axis
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

    def level_up(self):
        # increase damage
        self.damage *= 2


class HealthBar(pygame.Surface):
    def __init__(self, width: int, height: int):
        self._width = width
        self._height = height
        super().__init__((width, height))

        self.fill(RED)

    def update_info(self, percentage: float):
        """Updates the healthbar with the given percentage"""
        self.fill(RED)
        pygame.draw.rect(self, GREEN, (0, 0, percentage * self._width, self._height))


def game():
    pygame.init()

    # CONSTANTS
    WIDTH = 800
    HEIGHT = 600
    SIZE = (WIDTH, HEIGHT)

    # Creating the Screen
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Collect Blocks")

    # Variables
    done = False
    clock = pygame.time.Clock()
    num_enemies = 5
    num_blocks = 100
    health_bar = HealthBar(200, 10)
    level = 1

    # Create a Sprite Group
    all_sprites_group = pygame.sprite.Group()
    block_sprites_group = pygame.sprite.Group()
    block2_sprites_group = pygame.sprite.Group()
    enemy_sprites_group = pygame.sprite.Group()

    # Create Enemies
    for _ in range(num_enemies):
        # Create an enemy
        enemy = Enemy()
        # Randomize movement
        random_x = random.choice([-5, -3, -1, 1, 3, 5])
        random_y = random.choice([-5, -3, -1, 1, 3, 5])
        enemy.vel_x, enemy.vel_y = random_x, random_y
        # Start them in the middle
        enemy.rect.center = (WIDTH / 2, HEIGHT / 2)

        all_sprites_group.add(enemy)
        enemy_sprites_group.add(enemy)

    # Create 100 blocks
    # Randomly place them throughout the screen
    for _ in range(num_blocks):
        block = Block(random.choice(choices), 20, 10)
        # Choose a random position for it
        block.rect.centerx = random.randrange(0, WIDTH)
        block.rect.centery = random.randrange(0, HEIGHT)

        all_sprites_group.add(block)
        block_sprites_group.add(block)

    for _ in range(int(num_blocks / 10)):
        block2 = Block2()
        # Choose a random position for it
        random_x = random.choice([-5, -3, -1, 1, 3, 5])
        random_y = random.choice([-5, -3, -1, 1, 3, 5])
        block2.vel_x, block2.vel_y = random_x, random_y

        all_sprites_group.add(block2)
        block2_sprites_group.add(block2)

    # Create a player
    player = Mario()
    player.rect.center = (WIDTH / 2, HEIGHT / 2)
    # Add the player to the sprite group
    all_sprites_group.add(player)

    # ------------ MAIN GAME LOOP
    while not done:
        # ------ MAIN EVENT LISTENER
        # when the user does something
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        # ------ GAME LOGIC
        all_sprites_group.update()

        # Keep enemies in screen
        for enemy in enemy_sprites_group:
            if enemy.rect.left < 0 or enemy.rect.right > WIDTH:
                enemy.vel_x = -enemy.vel_x
            if enemy.rect.top < 0 or enemy.rect.bottom > HEIGHT:
                enemy.vel_y = -enemy.vel_y

        for block2 in block2_sprites_group:
            block2.rect.x += block2.vel_x
            block2.rect.y += block2.vel_y
            if block2.rect.left < 0 or block2.rect.right > WIDTH:
                block2.vel_x = -block2.vel_x
            if block2.rect.top < 0 or block2.rect.bottom > HEIGHT:
                block2.vel_y = -block2.vel_y

        # Collision between Player and Blocks
        blocks_collided = pygame.sprite.spritecollide(player, block_sprites_group, True)
        blocks2_collided = pygame.sprite.spritecollide(
            player, block2_sprites_group, True
        )
        # if the blocks_collided list has something in it
        # print Mario has collided with a block!
        for block in blocks_collided:
            if type(block) is Block:
                print("Player score: ", player.incr_score(block.point_value))

        for block2 in blocks2_collided:
            if type(block2) is Block2:
                print("Player score: ", player.incr_score(block2.point_value))

        # Fill blocks if block list is empty
        # Add more blocks and add one enemy
        if not block_sprites_group:
            level += 1

            for _ in range(num_blocks):
                block = Block(random.choice(choices), 20, 10)
                # Choose a random position for it
                block.rect.centerx = random.randrange(0, WIDTH)
                block.rect.centery = random.randrange(0, HEIGHT)

                block.level_up(level)

                all_sprites_group.add(block)
                block_sprites_group.add(block)

            for _ in range(int(num_blocks / 10)):
                block2 = Block2()
                # Choose a random position for it
                random_x = random.choice([-5, -3, -1, 1, 3, 5])
                random_y = random.choice([-5, -3, -1, 1, 3, 5])
                block2.vel_x, block2.vel_y = random_x, random_y

                block2.level_up(level)

                all_sprites_group.add(block2)
                block2_sprites_group.add(block2)

            enemy = Enemy()
            random_x = random.choice([-5, -3, -1, 1, 3, 5])
            random_y = random.choice([-5, -3, -1, 1, 3, 5])
            enemy.vel_x, enemy.vel_y = random_x, random_y
            # Start them in the middle
            enemy.rect.center = (WIDTH / 2, HEIGHT / 2)
            all_sprites_group.add(enemy)
            enemy_sprites_group.add(enemy)

            for enemy in enemy_sprites_group:
                enemy.level_up()

        # Collision between Player and Enemies
        enemies_collided = pygame.sprite.spritecollide(
            player, enemy_sprites_group, False
        )
        for enemy in enemies_collided:
            # decrease mario's life
            player.calc_damage(enemy.damage)

        health_bar.update_info(player.get_damage_percentage())

        # Game ends when Player's health is zero or less
        if player.health <= 0:
            done = True

        # ------ DRAWING TO SCREEN
        screen.fill(WHITE)
        all_sprites_group.draw(screen)
        screen.blit(health_bar, (10, 10))

        # Update screen
        pygame.display.flip()

        # ------ CLOCK TICK
        clock.tick(60)  # 60 fps

    # Display final score:
    print("Thanks for playing!")
    print("Final score is:", player.points)

    pygame.quit()


if __name__ == "__main__":
    game()
