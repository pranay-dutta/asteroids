from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
  def __int__(self, x, y, radius):
    super().__init__(x, y, radius)

  def split(self):
    self.kill()
    if self.radius <= ASTEROID_MIN_RADIUS: return # small asteroid got killed

    log_event("asteroid_split")
    angle = random.uniform(20, 50) # random angle between 20 and 50

    v1 = self.velocity.rotate(angle)
    v2 = self.velocity.rotate(-angle)

    radius = self.radius - ASTEROID_MIN_RADIUS

    # split into two new astroids
    a1 = Asteroid(self.position.x, self.position.y, radius)
    a2 = Asteroid(self.position.x, self.position.y, radius)

    # increse velocity for the new smaller astroids
    a1.velocity = v1 * 1.2
    a2.velocity = v2 * 1.2

  def draw(self, screen):
    pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

  def update(self, dt):
    self.position += self.velocity * dt
