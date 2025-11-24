import pygame
from material import rubber as material
from particle import Particle
from pygame.locals import QUIT

pygame.init()
wall_material = material
width,height = 800,600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Particle Simulation")

clock = pygame.time.Clock()
dt = 0.016
particles = [
    Particle(200, 50, vx=150, vy=0, mass=2, radius=20),
    Particle(400, 100, vx=-100, vy=0, mass=1, radius=15),
    Particle(600, 50, vx=50, vy=0, mass=1.5, radius=18)
]

restitution = 0.8
friction = 0.98

running = True
while running:
    screen.fill((30,30,30))
    
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
            
    for p in particles:
        p.update(dt)
    
    for p in particles:
        p.check_wall_collision(width,height,wall_material)
        
    for i in range(len(particles)):
        for j in range(i + 1, len(particles)):
            particles[i].check_p2p_collision(particles[j])
    
    for p in particles:
        pygame.draw.circle(screen, (255, 100, 100), (int(p.x), int(p.y)), p.radius)
        
    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()