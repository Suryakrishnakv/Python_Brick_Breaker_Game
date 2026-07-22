import tkinter as tk
import random

# -------------------------------
# Setup Window
# -------------------------------
root = tk.Tk()
root.title("Brick Breaker Game")
root.geometry("500x600")
root.resizable(False, False)

# -------------------------------
# Canvas
# -------------------------------
canvas = tk.Canvas(root, width=500, height=600, bg="black")
canvas.pack()

# -------------------------------
# Game Variables
# -------------------------------
paddle_speed = 20
ball_speed = 4
balls = []
bricks = []
score = 0
level = 1
game_running = True

# -------------------------------
# Create Paddle
# -------------------------------
paddle = canvas.create_rectangle(200, 560, 300, 570, fill="cyan")

# -------------------------------
# Create Bricks
# -------------------------------
def create_bricks(rows=5, cols=8):
    brick_colors = ["red", "orange", "yellow", "green", "blue"]
    for i in range(rows):
        for j in range(cols):
            x1 = 10 + j * 60
            y1 = 30 + i * 25
            x2 = x1 + 50
            y2 = y1 + 20
            color = brick_colors[i % len(brick_colors)]
            brick = canvas.create_rectangle(x1, y1, x2, y2, fill=color, width=2)
            bricks.append(brick)

# -------------------------------
# Create Ball
# -------------------------------
def create_ball():
    x = random.randint(200, 300)
    y = 300
    ball = canvas.create_oval(x, y, x + 15, y + 15, fill="white")
    dx = random.choice([-ball_speed, ball_speed])
    dy = -ball_speed
    balls.append({"id": ball, "dx": dx, "dy": dy})

# -------------------------------
# Move Paddle
# -------------------------------
def move_left(event):
    x1, y1, x2, y2 = canvas.coords(paddle)
    if x1 > 0:
        canvas.move(paddle, -paddle_speed, 0)

def move_right(event):
    x1, y1, x2, y2 = canvas.coords(paddle)
    if x2 < 500:
        canvas.move(paddle, paddle_speed, 0)

# -------------------------------
# Game Over
# -------------------------------
def game_over():
    global game_running
    game_running = False
    canvas.create_rectangle(0, 0, 500, 600, fill="black", stipple="gray50")
    canvas.create_text(250, 250, text="GAME OVER!", fill="red", font=("Arial", 28, "bold"))
    canvas.create_text(250, 300, text=f"Score: {score}", fill="white", font=("Arial", 16, "bold"))
    restart_btn = tk.Button(root, text="Restart", bg="yellow", font=("Arial", 14, "bold"), command=restart_game)
    canvas.create_window(250, 350, window=restart_btn)

# -------------------------------
# Restart
# -------------------------------
def restart_game():
    global balls, bricks, score, game_running, level, ball_speed
    canvas.delete("all")
    balls.clear()
    bricks.clear()
    score = 0
    level = 1
    ball_speed = 4
    game_running = True

    global paddle, score_text, level_text
    paddle = canvas.create_rectangle(200, 560, 300, 570, fill="cyan")
    score_text = canvas.create_text(60, 15, text="Score: 0", fill="white", font=("Arial", 14, "bold"))
    level_text = canvas.create_text(440, 15, text="Level: 1", fill="white", font=("Arial", 14, "bold"))

    create_bricks()
    create_ball()
    update_game()

# -------------------------------
# Update Score & Level
# -------------------------------
score_text = canvas.create_text(60, 15, text="Score: 0", fill="white", font=("Arial", 14, "bold"))
level_text = canvas.create_text(440, 15, text="Level: 1", fill="white", font=("Arial", 14, "bold"))

def update_score():
    global score
    score += 10
    canvas.itemconfig(score_text, text=f"Score: {score}")

def update_level():
    global level, ball_speed
    level += 1
    ball_speed += 1
    canvas.itemconfig(level_text, text=f"Level: {level}")

    # Show Level Up message
    msg = canvas.create_text(250, 300, text=f"🎯 LEVEL {level} 🎯", fill="yellow", font=("Arial", 28, "bold"))
    root.after(1000, lambda: canvas.delete(msg))

# -------------------------------
# Next Level Setup
# -------------------------------
def next_level():
    global balls, bricks
    balls.clear()
    bricks.clear()
    create_bricks()
    create_ball()
    update_level()

# -------------------------------
# Main Game Loop
# -------------------------------
def update_game():
    global balls, game_running, score

    if not game_running:
        return

    for ball_data in balls[:]:
        ball = ball_data["id"]
        dx = ball_data["dx"]
        dy = ball_data["dy"]

        canvas.move(ball, dx, dy)
        x1, y1, x2, y2 = canvas.coords(ball)

        # Bounce on walls
        if x1 <= 0 or x2 >= 500:
            ball_data["dx"] = -dx
        if y1 <= 0:
            ball_data["dy"] = -dy

        # Paddle collision
        px1, py1, px2, py2 = canvas.coords(paddle)
        if y2 >= py1 and x2 > px1 and x1 < px2 and dy > 0:
            ball_data["dy"] = -dy

        # Brick collision
        for brick in bricks[:]:
            bx1, by1, bx2, by2 = canvas.coords(brick)
            if not (x2 < bx1 or x1 > bx2 or y2 < by1 or y1 > by2):
                canvas.delete(brick)
                bricks.remove(brick)
                ball_data["dy"] = -dy
                update_score()

                # 🎯 Bonus: Add another ball occasionally
                if score % 100 == 0:
                    create_ball()
                break

        # Missed ball
        if y2 > 600:
            canvas.delete(ball)
            balls.remove(ball_data)
            if not balls:
                game_over()
                return

    # 🎮 Next level trigger
    if len(bricks) == 0:
        next_level()

    root.after(20, update_game)

# -------------------------------
# Bindings
# -------------------------------
root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

# -------------------------------
# Start Game
# -------------------------------
create_bricks()
create_ball()
update_game()
root.mainloop()
