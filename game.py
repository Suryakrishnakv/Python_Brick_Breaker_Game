import tkinter as tk
import random

# -------------------------------
# Setup Window
# -------------------------------
root = tk.Tk()
root.title("Catch The Fruit Game")
root.geometry("400x600")
root.resizable(False, False)

# -------------------------------
# Canvas
# -------------------------------
canvas = tk.Canvas(root, width=400, height=600, bg="lightblue")
canvas.pack()

# -------------------------------
# Game Variables
# -------------------------------
basket_speed = 20
fruit_speed = 5
score = 0
game_running = True
fruits = []
colors = ["red", "orange", "yellow", "green", "purple", "pink"]

# -------------------------------
# Basket (Player)
# -------------------------------
basket = canvas.create_rectangle(160, 550, 240, 570, fill="brown")

# -------------------------------
# Labels
# -------------------------------
score_label = tk.Label(root, text="Score: 0", font=("Arial", 14, "bold"))
score_label.place(x=10, y=10)

# -------------------------------
# Basket Movement
# -------------------------------
def move_left(event):
    x1, y1, x2, y2 = canvas.coords(basket)
    if x1 > 0:
        canvas.move(basket, -basket_speed, 0)

def move_right(event):
    x1, y1, x2, y2 = canvas.coords(basket)
    if x2 < 400:
        canvas.move(basket, basket_speed, 0)

# -------------------------------
# Fruit Creation
# -------------------------------
def create_fruit():
    x = random.randint(20, 380)
    color = random.choice(colors)
    fruit = canvas.create_oval(x, 0, x + 30, 30, fill=color, outline="")
    fruits.append(fruit)

# -------------------------------
# Move Fruits
# -------------------------------
def move_fruits():
    global score, game_running

    for fruit in fruits[:]:
        canvas.move(fruit, 0, fruit_speed)
        x1, y1, x2, y2 = canvas.coords(fruit)

        # Check if fruit caught by basket
        bx1, by1, bx2, by2 = canvas.coords(basket)
        if (x2 > bx1 and x1 < bx2 and y2 >= by1 and y1 <= by2):
            fruits.remove(fruit)
            canvas.delete(fruit)
            score += 10
            score_label.config(text=f"Score: {score}")

        # Missed fruit
        elif y1 > 600:
            fruits.remove(fruit)
            canvas.delete(fruit)
            game_over()

# -------------------------------
# Game Over
# -------------------------------
def game_over():
    global game_running
    game_running = False
    canvas.create_rectangle(0, 0, 400, 600, fill="black", stipple="gray25")
    canvas.create_text(200, 250, text="GAME OVER!", fill="red", font=("Arial", 32, "bold"))
    canvas.create_text(200, 300, text=f"Score: {score}", fill="white", font=("Arial", 18))
    restart_btn = tk.Button(root, text="Restart", font=("Arial", 14, "bold"), bg="yellow", command=restart_game)
    canvas.create_window(200, 350, window=restart_btn)

# -------------------------------
# Restart Game
# -------------------------------
def restart_game():
    global score, game_running, fruits
    score = 0
    score_label.config(text="Score: 0")
    game_running = True
    for fruit in fruits:
        canvas.delete(fruit)
    fruits.clear()
    canvas.coords(basket, 160, 550, 240, 570)
    update_game()

# -------------------------------
# Main Game Loop
# -------------------------------
def update_game():
    if not game_running:
        return

    move_fruits()

    # Random fruit spawn
    if random.randint(1, 20) == 1:
        create_fruit()

    root.after(50, update_game)

# -------------------------------
# Bind Keys
# -------------------------------
root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

# -------------------------------
# Start Game
# -------------------------------
update_game()
root.mainloop()
