class PowerUp:
    def __init__(self, canvas, x, y, size, color):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.id = self.canvas.create_oval(x, y, x + size, y + size, fill=color)

    def remove(self):
        self.canvas.delete(self.id)
