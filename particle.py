import math
from material import default_material

class Particle:
    def __init__(self, x, y, vx=0, vy=0, mass=1, gravity=9.8, radius=10, material=None):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.mass = mass
        self.gravity = gravity
        self.radius = radius
        
        self.material = material or default_material
        self.restitution = self.material.restitution
        self.friction = self.material.friction
        
        self.forces = []
        
    def apply_force(self, fx, fy):
        self.forces.append((fx, fy))
    
    def update(self, dt):
        # Gravity force
        fg = self.mass * self.gravity
        total_fx, total_fy = 0, fg

        # Add all other forces applied this frame
        for fx, fy in self.forces:
            total_fx += fx
            total_fy += fy

        # Clear forces
        self.forces = []

        # Update velocity (v = v + a*dt)
        self.vx += (total_fx / self.mass) * dt
        self.vy += (total_fy / self.mass) * dt

        # Update position (x = x + v*dt)
        self.x += self.vx * dt
        self.y += self.vy * dt
        
    def check_p2p_collision(self,other):
        dx = other.x - self.x
        dy = other.y - self.y
        distance = math.hypot(dx,dy)
        if distance == 0:
            distance = 0.01 

        min_dist = self.radius + other.radius
        
        if distance < min_dist:
            nx, ny = dx/distance, dy/distance
            
            dvx = self.vx - other.vx
            dvy = self.vy - other.vy
            rel_vel = dvx * nx + dvy * ny
            
            if rel_vel > 0:
                return
            
            effective_restitution = (self.restitution + other.restitution) / 2

            m1, m2 = self.mass, other.mass
            impulse = (1 + effective_restitution) * rel_vel / (1/m1 + 1/m2)

            self.vx -= impulse * nx / m1
            self.vy -= impulse * ny / m1
            other.vx += impulse * nx / m2
            other.vy += impulse * ny / m2

            overlap = min_dist - distance
            self.x -= (overlap * nx * m2) / (m1 + m2)
            self.y -= (overlap * ny * m2) / (m1 + m2)
            other.x += (overlap * nx * m1) / (m1 + m2)
            other.y += (overlap * ny * m1) / (m1 + m2)
        


        
    def check_wall_collision(self, width, height, wall_material):
        effective_restitution = (self.restitution + wall_material.restitution) / 2
        #Left Border
        if self.x - self.radius < 0:
            self.x = self.radius
            self.vx = -self.vx * effective_restitution
        
        #Right Border
        if self.x + self.radius > width:
            self.x = width - self.radius
            self.vx = -self.vx * effective_restitution
            
        #Top Border
        if self.y - self.radius < 0:
            self.y = self.radius
            self.vy = -self.vy * effective_restitution
        
        #Bottom Border
        if self.y + self.radius > height:
            self.y = height - self.radius
            self.vy = -self.vy * effective_restitution
            
            self.vx *= wall_material.friction
            
            if abs(self.vx) < 0.1:
                self.vx = 0

    
    def __repr__(self):
        return f"Particle(x={self.x:.2f}, y={self.y:.2f}, vx={self.vx:.2f}, vy={self.vy:.2f}, material={self.material.name})"


    
    
    
    