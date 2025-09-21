import tkinter as tk
from tkinter import messagebox
import random
import csv
import datetime
import pandas as pd

from ball import Ball
from paddle import Paddle
from powerup import PowerUp

WINNING_SCORE = 5

class PongGame:
    def __init__(self, master):
        self.master = master
        self.canvas_width = 600
        self.canvas_height = 400
        self.canvas = tk.Canvas(master, width=self.canvas_width, height=self.canvas_height, bg="black")
        self.canvas.pack()

        # Default settings
        self.ball_speed = 4
        self.paddle_height = 100

        # Initialize scores
        self.score_left = 0
        self.score_right = 0

        # Create game objects
        self.left_paddle = Paddle(self.canvas, 20, 150, 10, self.paddle_height, "white", speed=5)
        self.right_paddle = Paddle(self.canvas, self.canvas_width - 30, 150, 10, self.paddle_height, "white", speed=5)
        self.ball = Ball(self.canvas, self.canvas_width // 2, self.canvas_height // 2, 10, "white", speed=self.ball_speed)
        self.powerup = None  # No power-up at start
        self.last_hit = None  # To track which paddle last hit the ball

        # Control panel for settings and leaderboard
        self.control_frame = tk.Frame(master)
        self.control_frame.pack(pady=5)
        tk.Button(self.control_frame, text="Settings", command=self.open_settings).pack(side=tk.LEFT, padx=5)
        tk.Button(self.control_frame, text="Leaderboard", command=self.open_leaderboard).pack(side=tk.LEFT, padx=5)

        # Bind key events for paddle control
        self.master.bind("<KeyPress>", self.key_press)
        self.master.bind("<KeyRelease>", self.key_release)
        self.pressed_keys = set()

        self.game_loop()

    def game_loop(self):
        self.ball.move()

        # Collision with paddles
        if self.ball.hit_paddle(self.left_paddle):
            self.ball.bounce_x()
            self.last_hit = self.left_paddle
        elif self.ball.hit_paddle(self.right_paddle):
            self.ball.bounce_x()
            self.last_hit = self.right_paddle

        # Bounce off top and bottom walls
        if self.ball.hit_wall(self.canvas_height):
            self.ball.bounce_y()

        # Scoring: ball passes left or right side
        if self.ball.x < 0:
            self.score_right += 1
            self.reset_ball()
        elif self.ball.x > self.canvas_width:
            self.score_left += 1
            self.reset_ball()

        # Game over when a winning score is reached
        if self.score_left >= WINNING_SCORE or self.score_right >= WINNING_SCORE:
            winner = "Player 1" if self.score_left >= WINNING_SCORE else "Player 2"
            self.record_score(winner)
            messagebox.showinfo("Game Over", f"{winner} wins!")
            self.score_left = 0
            self.score_right = 0

        # Update paddle movement based on key presses
        self.left_paddle.update(self.pressed_keys, up_key="w", down_key="s", canvas_height=self.canvas_height)
        self.right_paddle.update(self.pressed_keys, up_key="Up", down_key="Down", canvas_height=self.canvas_height)

        # Power-up: spawn occasionally and check for collision
        if self.powerup is None:
            if random.random() < 0.005:
                x = random.randint(100, self.canvas_width - 100)
                y = random.randint(50, self.canvas_height - 50)
                self.powerup = PowerUp(self.canvas, x, y, 15, "yellow")
        else:
            if self.ball.hit_powerup(self.powerup):
                if self.last_hit:
                    self.last_hit.enlarge(20)
                self.powerup.remove()
                self.powerup = None

        # Update score display (clear and redraw)
        self.canvas.delete("score")
        self.canvas.create_text(self.canvas_width // 2, 20,
                                text=f"{self.score_left} : {self.score_right}",
                                fill="white", font=("Arial", 20), tag="score")

        self.master.after(20, self.game_loop)

    def reset_ball(self):
        self.ball.reset_position(self.canvas_width // 2, self.canvas_height // 2, self.ball_speed)
        self.last_hit = None

    def key_press(self, event):
        self.pressed_keys.add(event.keysym)

    def key_release(self, event):
        self.pressed_keys.discard(event.keysym)

    def open_settings(self):
        settings_window = tk.Toplevel(self.master)
        settings_window.title("Settings")

        tk.Label(settings_window, text="Ball Speed").grid(row=0, column=0, padx=5, pady=5)
        ball_speed_scale = tk.Scale(settings_window, from_=2, to=8, orient=tk.HORIZONTAL)
        ball_speed_scale.set(self.ball_speed)
        ball_speed_scale.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(settings_window, text="Paddle Height").grid(row=1, column=0, padx=5, pady=5)
        paddle_height_scale = tk.Scale(settings_window, from_=50, to=150, orient=tk.HORIZONTAL)
        paddle_height_scale.set(self.paddle_height)
        paddle_height_scale.grid(row=1, column=1, padx=5, pady=5)

        def apply_settings():
            self.ball_speed = ball_speed_scale.get()
            self.paddle_height = paddle_height_scale.get()
            self.ball.update_speed(self.ball_speed)
            self.left_paddle.update_height(self.paddle_height)
            self.right_paddle.update_height(self.paddle_height)
            settings_window.destroy()

        tk.Button(settings_window, text="Apply", command=apply_settings).grid(row=2, column=0, columnspan=2, pady=10)

    def open_leaderboard(self):
        leaderboard_window = tk.Toplevel(self.master)
        leaderboard_window.title("Leaderboard")
        try:
            df = pd.read_csv("highscores.csv", header=None, names=["Winner", "Score", "Date"])
            df = df.sort_values(by="Score", ascending=False).head(10)
            leaderboard_text = df.to_string(index=False)
        except Exception:
            leaderboard_text = "No high scores yet."
        tk.Label(leaderboard_window, text=leaderboard_text, font=("Courier", 12)).pack(padx=10, pady=10)

    def record_score(self, winner):
        score = self.score_left if winner == "Player 1" else self.score_right
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("highscores.csv", "a", newline="") as f:
            import csv  # Import here to keep things simple if not needed elsewhere.
            writer = csv.writer(f)
            writer.writerow([winner, score, now])
