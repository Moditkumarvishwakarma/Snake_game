import pygame
from pygame.locals import *
import time
import random

size=40


class Apple:
    def __init__(self, parent_screen):
        #stores screen refrences
        self.parent_screen = parent_screen
        
        #load apple image
        self.image = pygame.image.load("apple.jpg").convert()
        
        #initial position
        self.x = size*3
        self.y = size*3




    def draw(self):

        #draw apple on screen
        self.parent_screen.blit(self.image, (self.x, self.y))
        pygame.display.flip()
    
    def move(self):
        #move apple to random position
        self.x=random.randint(1,24)*size
        self.y=random.randint(1,19)*size


class Snake:
    def __init__(self, parent_screen,length):
        
        #store screen
        self.parent_screen = parent_screen

        #load snake block image
        self.block = pygame.image.load("block.jpg").convert()
        
        #initial length
        self.length = 1

        #store snake body position
        self.x = [size]*length
        self.y = [size]*length
        
        #initial direction
        self.direction = 'down'
    

       
    def increase_length(self):
        #increase snake length by 1 when it eats an apple
        self.length += 1
        self.x.append(-1)
        self.y.append(-1)
    
    # Methods to change the direction of the snake
    def move_up(self):
        self.direction = 'up'

    def move_down(self):
        self.direction = 'down'

    def move_left(self):
        self.direction = 'left'

    def move_right(self):
        self.direction = 'right'
      

    def draw(self):
        #draw snake blocks on screen
        for i in range(self.length):
            self.parent_screen.blit(self.block, (self.x[i], self.y[i]))
       
        pygame.display.flip()

  

    def walk(self):
        #move snake body 

        for i in range(self.length-1, 0, -1):
            self.x[i] = self.x[i-1]
            self.y[i] = self.y[i-1]
        
        #move head based on direction 
        if self.direction == 'up':
            self.y[0] -= size
        elif self.direction == 'down':
            self.y[0] += size
        elif self.direction == 'left':
            self.x[0] -= size
        elif self.direction == 'right':
            self.x[0] += size
        
        #redraw snake after moving
        self.draw()



class Game:
    def __init__(self):
        
        #initialize pygame and set up the game window
        pygame.init()
        pygame.display.set_caption("Snake And Apple Game")
        
        #initialize sound
        pygame.mixer.init()
        self.play_background_music()
        
        #create game window
        self.surface = pygame.display.set_mode((1000, 800))

        #create snake and apple objects
        self.snake = Snake(self.surface,6)
        self.snake.draw()

        self.apple = Apple(self.surface)
        self.apple.draw()
        
        #game speed
        self.speed = 0.2 

    def play_sound(self, sound):
        
        #play sound effect
        sound = pygame.mixer.Sound(sound)
        pygame.mixer.Sound.play(sound)

    def play_background_music(self):
        
        #play background music in loop
        pygame.mixer.music.load("background.mp3")
        pygame.mixer.music.play(-1, 0)

    
    def reset(self):

        #reset game after game over
        self.snake = Snake(self.surface,1)
        self.apple = Apple(self.surface)
        self.speed = 0.2 

    

    def render_background(self):

        #draw background image
        bg=pygame.image.load("back.jpg").convert()
        self.surface.blit(bg, (0, 0))
      


    def is_collision(self, x1, y1, x2, y2):

        #check collision between two objects
        if x1 >= x2 and x1 < x2 + size:
            if y1 >= y2 and y1 < y2 + size:
                return True
        return False
    
    
    def play(self):
        
        # main game logic
        self.render_background()#draw background
        self.snake.walk()#move snake
        self.apple.draw()#draw apple
        self.display_score()#show score
        pygame.display.flip()

        #collision: snake eats apple
        if self.is_collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
            self.play_sound("eat.wav")
            self.snake.increase_length()
            self.apple.move()

            score = self.snake.length - 1
            if score % 5 == 0:
                self.speed -= 0.02
                if self.speed < 0.05:
                    self.speed = 0.05


        #snake collision with itself
        for i in range(3, self.snake.length):
            if self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
                self.play_sound("over.wav")
                raise "Game Over"
        
        #snake collision with the boundaries
        if self.snake.x[0] < 0 or self.snake.x[0] > 1000-size or self.snake.y[0] < 0 or self.snake.y[0] > 800-size:
            self.play_sound("over.wav")
            raise "Game Over"
        
    def display_score(self):

        #show score on screen
        font = pygame.font.SysFont('verdana', 30, bold=True)
        score = font.render(f"Score: {self.snake.length-1}", True, (200, 200, 200))
        self.surface.blit(score, (750, 10))

    def show_game_over(self):

        #show game over screen
        self.render_background()
        font = pygame.font.SysFont('verdana', 25, bold=True)
        line1 = font.render(f"Game Over! Your Score: {self.snake.length-1}", True, (200, 200, 200))
        self.surface.blit(line1, (350, 350))
        line2 = font.render("To play again press Enter.To exit press Escape!", True, (200, 200, 200))
        self.surface.blit(line2, (180, 420))
        pygame.display.flip()
        pygame.mixer.music.pause()
        pygame.display.flip()


    def run(self):
        #main game loop 
        running = True
        pause=False

        while running:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = False
                    
                    #restart game
                    if event.key == K_RETURN:
                        pygame.mixer.music.unpause()
                        pause = False

                    #control snake movement
                    if not pause:    
                        if event.key == K_UP:
                            self.snake.move_up()

                        if event.key == K_DOWN:
                            self.snake.move_down()

                        if event.key == K_LEFT:
                            self.snake.move_left()

                        if event.key == K_RIGHT:
                            self.snake.move_right()

                        if event.key == K_RETURN:
                            pause = False

                elif event.type == QUIT:
                    running = False
            try:
                if not pause:
                   self.play()
            except Exception as e:
                 
                 #game over handling
                self.show_game_over()

                pause=True
                self.reset()
                
            time.sleep(self.speed)


if __name__ == "__main__":
    game = Game()
    game.run()

