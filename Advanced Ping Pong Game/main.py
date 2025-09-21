import tkinter as tk
from pong_game import PongGame

def main():
    root = tk.Tk()
    root.title("Advanced Ping Pong Game")
    game = PongGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
