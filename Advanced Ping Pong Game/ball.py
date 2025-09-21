import random

class Ball:
    def __init__(self, canvas, x, y, diameter, color, speed=4):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.diameter = diameter
        self.color = color
        self.speed = speed
        self.dx = speed * random.choice([-1, 1])
        self.dy = speed * random.choice([-1, 1])
        self.id = self.canvas.create_oval(x, y, x + diameter, y + diameter, fill=color)

    def move(self):
        self.x += self.dx
        self.y += self.dy
        self.canvas.move(self.id, self.dx, self.dy)

    def hit_paddle(self, paddle):
        paddle_coords = self.canvas.coords(paddle.id)
        ball_coords = self.canvas.coords(self.id)
        return (ball_coords[2] >= paddle_coords[0] and ball_coords[0] <= paddle_coords[2] and
                ball_coords[3] >= paddle_coords[1] and ball_coords[1] <= paddle_coords[3])

    def hit_wall(self, canvas_height):
        ball_coords = self.canvas.coords(self.id)
        return ball_coords[1] <= 0 or ball_coords[3] >= canvas_height

    def bounce_x(self):
        self.dx = -self.dx

    def bounce_y(self):
        self.dy = -self.dy

    def reset_position(self, x, y, speed):
        self.canvas.coords(self.id, x, y, x + self.diameter, y + self.diameter)
        self.x = x
        self.y = y
        self.speed = speed
        self.dx = speed * random.choice([-1, 1])
        self.dy = speed * random.choice([-1, 1])

    def update_speed(self, new_speed):
        sign_x = 1 if self.dx >= 0 else -1
        sign_y = 1 if self.dy >= 0 else -1
        self.speed = new_speed
        self.dx = new_speed * sign_x
        self.dy = new_speed * sign_y

    def redraw(self):
        self.canvas.coords(self.id, self.x, self.y, self.x + self.diameter, self.y + self.diameter)

    def hit_powerup(self, powerup):
        ball_coords = self.canvas.coords(self.id)
        powerup_coords = self.canvas.coords(powerup.id)
        return (ball_coords[2] >= powerup_coords[0] and ball_coords[0] <= powerup_coords[2] and
                ball_coords[3] >= powerup_coords[1] and ball_coords[1] <= powerup_coords[3])
