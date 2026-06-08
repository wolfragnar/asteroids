import pygame
from shot import Shot

from circleshape import CircleShape

from constants import (
    PLAYER_RADIUS, 
    PLAYER_SPEED, 
    PLAYER_TURN_SPEED, 
    PLAYER_SHOT_SPEED, 
    PLAYER_SHOOT_COOLDOWN_SECONDS, 
    LINE_WIDTH
)

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        # decrease shot timer by one game tick (dt)
        self.shot_cooldown -= dt
        # player input
        keys = pygame.key.get_pressed()
        # resolve input
        if keys[pygame.K_a]:
            return self.rotate(-dt)
        if keys[pygame.K_d]:
            return self.rotate(dt)
        if keys[pygame.K_w]:
            return self.move(dt)
        if keys[pygame.K_s]:
            return self.move(-dt)
        if keys[pygame.K_SPACE]:
            return self.shoot()

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_speed_vector

    def shoot(self):
        if self.shot_cooldown > 0:
            return # Don't shoot if timer did not run out
        shot = Shot(self.position[0], self.position[1])
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_speed_vector = rotated_vector * PLAYER_SHOT_SPEED
        shot.velocity = rotated_speed_vector
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
