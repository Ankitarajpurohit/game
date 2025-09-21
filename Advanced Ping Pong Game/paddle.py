class Paddle:
    def __init__(self, canvas, x, y, width, height, color, speed=5):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.speed = speed
        self.id = self.canvas.create_rectangle(x, y, x + width, y + height, fill=color)

    def update(self, keys, up_key, down_key, canvas_height):
        if up_key in keys:
            self.move(-self.speed, canvas_height)
        if down_key in keys:
            self.move(self.speed, canvas_height)

    def move(self, dy, canvas_height):
        self.y += dy
        if self.y < 0:
            self.y = 0
        if self.y + self.height > canvas_height:
            self.y = canvas_height - self.height
        self.redraw()

    def redraw(self):
        self.canvas.coords(self.id, self.x, self.y, self.x + self.width, self.y + self.height)

    def update_height(self, new_height):
        self.height = new_height
        self.redraw()

    def enlarge(self, increment):
        self.height += increment
        self.redraw()
