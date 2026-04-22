import math

def calculate_physics(balls, friction):
    for b in balls:
        if b.get('pocketed'): continue
        b['x'] += b['vx']
        b['y'] += b['vy']
        b['vx'] *= friction
        b['vy'] *= friction
    return balls