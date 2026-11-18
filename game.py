import pygame
import sys
import random

pygame.init()

running = True

WIDTH = 800
HEIGHT = 600

SCREEN = pygame.display.set_mode((WIDTH,HEIGHT)) # Arg: width and height

clock = pygame.time.Clock()

event_rectangle  = pygame.USEREVENT + 1 # custom event
pygame.time.set_timer(event_rectangle, 800)
rectangle_group = pygame.sprite.Group()

event_circle = pygame.USEREVENT + 2 # custom.event
pygame.time.set_timer(event_circle, 800)
Circle_group = pygame.sprite.Group()

event_triangle = pygame.USEREVENT + 3
pygame.time.set_timer(event_triangle, 800)
Triangle_group = pygame.sprite.Group()

event_hexagon = pygame.USEREVENT + 4
pygame.time.set_timer(event_hexagon, 800)
Hexagon_group = pygame.sprite.Group()

all_sprites_group = pygame.sprite.Group()

list_shapes = ["Rectangle", "Circle", "Triangle", "Hexagon"]
color = random.choice(list_shapes)

score = 0
nb_of_life = 3

game_active = True

def display_color():
    
    text_font = pygame.font.Font(None, 50)
    text_surf = text_font.render(f"Target: {color}", False, "black")
    text_rect = text_surf.get_rect(center = (400, 25))
    SCREEN.blit(text_surf, text_rect)
    
def display_score():
     
    text_font = pygame.font.Font(None, 50)
    text_surf = text_font.render(f"Score: {score}", False, "black")
    text_rect = text_surf.get_rect(midright = (750, 25))
    SCREEN.blit(text_surf, text_rect)
    
def display_nb_of_life():
    
    text_font = pygame.font.Font(None, 50)
    text_surf = text_font.render(f"Lives: {nb_of_life}", False, "black")
    text_rect = text_surf.get_rect(midleft = (25, 25))
    SCREEN.blit(text_surf, text_rect)
    
def display_game_over():
    
    text_font = pygame.font.Font(None, 100)
    text_surf = text_font.render("Game Over", False, "black")
    text_rect = text_surf.get_rect(center = (400, 100))
    SCREEN.blit(text_surf, text_rect)

def display_your_score():
    
    text_font = pygame.font.Font(None, 75)
    text_surf = text_font.render(f"Your score is: {score}", False, "black")
    text_rect = text_surf.get_rect(center = (400, 300))
    SCREEN.blit(text_surf, text_rect)

def display_messsage_restart():
    
    text_font = pygame.font.Font(None, 50)
    text_surf = text_font.render(f"Press R to restart", False, "black")
    text_rect = text_surf.get_rect(center = (400, 500))
    SCREEN.blit(text_surf, text_rect)
    
def display_controls():
    
    text_font = pygame.font.Font(None, 28)
    text_surf = text_font.render(f"Controls: Left click or Space", False, "black")
    text_rect = text_surf.get_rect(center = (400, 575))
    SCREEN.blit(text_surf, text_rect)
    

class Shape(pygame.sprite.Sprite):
    
    def __init__(self, name, size):
        
       super().__init__()
       self.name = name
       self.surf = pygame.Surface(size, pygame.SRCALPHA)
       self.rect = self.surf.get_rect(
            center = (random.randint(20, WIDTH), random.randint(-40, -5))
            )
       self.speed = random.randint(5, 10) 
         
    def update(self):
       
       "Move the shape from top to bottom"
       global nb_of_life
       
       self.rect.move_ip(0, self.speed)
       if self.rect.top >= HEIGHT:
           self.kill() # Removes the object in every group
           if self.name == color:
               nb_of_life -= 1
               
class Rectangle(Shape):
    
    def __init__(self):
        
        super().__init__("Rectangle", (70, 40))
        self.surf.fill("green")

class Circle(Shape):
    
    def __init__(self):
        
        super().__init__("Circle", (50,50))
        pygame.draw.circle(self.surf, "white", (25,25), 25)
              
class Triangle(Shape):
    
    def __init__(self):
         
        super().__init__("Triangle", (50,50))
        pygame.draw.polygon(self.surf, "red", [(0, 50), (25,0), (50,50)])
            
class Hexagon(Shape):
    
    def __init__(self):
        
        super().__init__("Hexagon", (50,50))
        pygame.draw.polygon(self.surf, "yellow", [(10, 0), (40,0), (50, 25), (40,50), (10,50), (0,25)])
        
while running:
    
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
            
        if game_active:
            
            if event.type == event_rectangle:
                rect = Rectangle()
                rectangle_group.add(rect)
                all_sprites_group.add(rect)
                
            elif event.type == event_circle:
                circle = Circle()
                Circle_group.add(circle)
                all_sprites_group.add(circle)
                
            elif event.type == event_triangle:
                triangle = Triangle()
                Triangle_group.add(triangle)
                all_sprites_group.add(triangle)
                
            elif event.type == event_hexagon:
                hexagon = Hexagon()
                Hexagon_group.add(hexagon)
                all_sprites_group.add(hexagon)
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for entity in all_sprites_group:
                    if entity.rect.collidepoint(event.pos) and event.button == 1 and entity.name == color:
                        entity.kill()
                        score += 1
                    elif entity.rect.collidepoint(event.pos) and event.button == 1 and entity.name != color:
                        score -= 1
                        if score < 0:
                            score = 0
                            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    
                    mouse_pos = pygame.mouse.get_pos()
                    
                    for entity in all_sprites_group:
                        if entity.rect.collidepoint(mouse_pos) and entity.name == color:
                            entity.kill()
                            score += 1
                        elif entity.rect.collidepoint(mouse_pos) and entity.name != color:
                            score -= 1
                            if score < 0:
                                score = 0
                    
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_active = True
                    nb_of_life = 3
                    score = 0
                    all_sprites_group.empty()
                    rectangle_group.empty()
                    Circle_group.empty()
                    Triangle_group.empty()
                    Hexagon_group.empty()
                    color = random.choice(list_shapes)
                
    if game_active:
        
        SCREEN.fill("blue")
        
        rectangle_group.update()
        
        Circle_group.update()
        
        Triangle_group.update()
        
        Hexagon_group.update()
    
        for entity in all_sprites_group: 
            SCREEN.blit(entity.surf, entity.rect)
           
        display_color()
        
        display_score()
        
        display_nb_of_life()
        
        display_controls()
        
        if nb_of_life == 0:
            game_active = False
            
    else:
        
        SCREEN.fill("green")
        display_game_over()
        display_your_score()
        display_messsage_restart()
        
    pygame.display.flip()
    clock.tick(30)
    
pygame.quit()     
sys.exit()