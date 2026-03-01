import pygame
import random
import sys

pygame.init()

# ------------------------------
# Screen setup
# ------------------------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Running Quiz Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 48)

# ------------------------------
# Colors
# ------------------------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 255)

# ------------------------------
# Player setup
# ------------------------------
player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 120, 50, 50)
player_speed = 10
lanes = [WIDTH // 4 - 50, WIDTH // 2 - 25, WIDTH * 3 // 4 - 50]  # 3 roads
player_lane = 1

# ------------------------------
# Questions database
# ------------------------------
questions = {
    1: [
        ("2 + 2 = ?", ["3", "4", "5"], "4"),
        ("What color is the sky?", ["Blue", "Green", "Red"], "Blue"),
        ("How many legs does a cat have?", ["2", "4", "6"], "4"),
    ],
    2: [
        ("5 - 3 = ?", ["1", "2", "3"], "2"),
        ("Which animal says 'Moo'?", ["Cow", "Dog", "Sheep"], "Cow"),
        ("Which number comes after 8?", ["7", "9", "10"], "9"),
    ],
    3: [
        ("10 ÷ 2 = ?", ["2", "5", "10"], "5"),
        ("Which planet do we live on?", ["Mars", "Earth", "Jupiter"], "Earth"),
        ("What shape has 3 sides?", ["Square", "Triangle", "Circle"], "Triangle"),
    ],
    4: [
        ("12 + 8 = ?", ["18", "20", "22"], "20"),
        ("Which gas do humans need to breathe?", ["Oxygen", "Carbon", "Helium"], "Oxygen"),
        ("Which direction does the sun rise?", ["East", "West", "North"], "East"),
    ],
    5: [
        ("15 - 6 = ?", ["7", "8", "9"], "9"),
        ("What is H2O?", ["Water", "Salt", "Sugar"], "Water"),
        ("Who is the national bird of USA?", ["Eagle", "Sparrow", "Crow"], "Eagle"),
    ],
    6: [
        ("25 ÷ 5 = ?", ["4", "5", "6"], "5"),
        ("Which planet is known as the Red Planet?", ["Earth", "Mars", "Jupiter"], "Mars"),
        ("What is the opposite of 'Hot'?", ["Cold", "Warm", "Cool"], "Cold"),
    ],
    7: [
        ("8 × 7 = ?", ["54", "56", "64"], "56"),
        ("What gas do plants take in?", ["Oxygen", "Carbon Dioxide", "Nitrogen"], "Carbon Dioxide"),
        ("Which continent is Egypt in?", ["Asia", "Africa", "Europe"], "Africa"),
    ],
    8: [
        ("9² = ?", ["81", "72", "99"], "81"),
        ("Boiling point of water (°C)?", ["100", "90", "120"], "100"),
        ("Who wrote 'Romeo and Juliet'?", ["Shakespeare", "Newton", "Einstein"], "Shakespeare"),
    ],
    9: [
        ("Simplify: 3x + 5x =", ["8", "8x", "15x"], "8x"),
        ("Symbol for Gold?", ["Ag", "Au", "Go"], "Au"),
        ("Which organ pumps blood?", ["Lungs", "Heart", "Kidney"], "Heart"),
    ],
    10: [
        ("5² + 3² = ?", ["34", "25", "49"], "34"),
        ("Who discovered gravity?", ["Newton", "Einstein", "Tesla"], "Newton"),
        ("Largest planet?", ["Earth", "Jupiter", "Saturn"], "Jupiter"),
    ]
}

# ------------------------------
# Helper functions
# ------------------------------
def draw_text(text, x, y, color=BLACK, font_choice=font):
    txt = font_choice.render(text, True, color)
    screen.blit(txt, (x, y))

def draw_question(question, options):
    draw_text(question, 100, 100, BLUE, big_font)
    y = 200
    for i, option in enumerate(options):
        draw_text(f"Road {i+1}: {option}", lanes[i], y, BLACK)
        y += 60

def show_message(message, color, delay=2000):
    screen.fill(WHITE)
    draw_text(message, WIDTH//3, HEIGHT//2, color, big_font)
    pygame.display.flip()
    pygame.time.delay(delay)

# ------------------------------
# Main Game Loop
# ------------------------------
def game_loop(grade):
    level = 1
    running = True

    while running and level <= 3:
        q, options, answer = random.choice(questions[grade])

        # Randomize road positions
        random.shuffle(options)
        correct_index = options.index(answer)

        answered = False
        show_question = True
        player_lane = 1
        player.x = lanes[player_lane]

        while not answered:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT and player_lane > 0:
                        player_lane -= 1
                    elif event.key == pygame.K_RIGHT and player_lane < 2:
                        player_lane += 1
                    elif event.key == pygame.K_SPACE:
                        answered = True

            player.x = lanes[player_lane]

            screen.fill(WHITE)

            # Draw 3 roads
            for i in range(3):
                pygame.draw.rect(screen, GRAY, (lanes[i] - 25, 0, 150, HEIGHT))

            # Draw player
            pygame.draw.rect(screen, BLUE, player)

            draw_question(q, options)
            draw_text(f"Level: {level}", 50, 20)
            draw_text("Press SPACE to choose this road!", 200, HEIGHT - 60, RED)

            pygame.display.flip()
            clock.tick(30)

        if player_lane == correct_index:
            show_message("✅ Correct! Moving to next level...", GREEN)
            level += 1
        else:
            show_message(f"💀 Wrong! The correct answer was {answer}.", RED)
            running = False
            break

    if level > 3:
        show_message("🏆 You won! All levels complete!", GREEN, delay=3000)
    else:
        show_message("GAME OVER!", RED, delay=3000)

# ------------------------------
# Grade selection screen
# ------------------------------
def main_menu():
    selecting = True
    grade = 1
    while selecting:
        screen.fill(WHITE)
        draw_text("🏃 Running Quiz Game", 250, 100, BLUE, big_font)
        draw_text("Select your Grade (1–10) and press ENTER", 180, 200, BLACK)
        draw_text(f"Current Grade: {grade}", 320, 300, GREEN)
        draw_text("↑ / ↓ to change grade | ENTER to start", 220, 400, RED)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and grade < 10:
                    grade += 1
                elif event.key == pygame.K_DOWN and grade > 1:
                    grade -= 1
                elif event.key == pygame.K_RETURN:
                    selecting = False

    return grade

# ------------------------------
# Run the game
# ------------------------------
if __name__ == "__main__":
    while True:
        chosen_grade = main_menu()
        game_loop(chosen_grade)