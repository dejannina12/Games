"""Neon Snake — a standalone Python/Tkinter game."""
import random
import tkinter as tk

CELL = 24
COLS, ROWS = 26, 20
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL
BG = '#10151f'
GRID = '#17212e'
GREEN = '#36e59a'
HEAD = '#adffcc'
PINK = '#ff547d'
WHITE = '#e8f1fa'
MUTED = '#8da2b8'
DIRECTIONS = {'Up': (0, -1), 'Down': (0, 1), 'Left': (-1, 0),
              'Right': (1, 0), 'w': (0, -1), 's': (0, 1),
              'a': (-1, 0), 'd': (1, 0)}


class SnakeGame:
    def __init__(self, root):
        self.root = root
        root.title('NEON SNAKE')
        root.configure(bg=BG)
        root.resizable(False, False)
        self.best = 0
        self.job = None

        header = tk.Frame(root, bg=BG, padx=16, pady=12)
        header.pack(fill='x')
        tk.Label(header, text='NEON SNAKE', bg=BG, fg=GREEN,
                 font=('Consolas', 22, 'bold')).pack(side='left')
        self.stats = tk.Label(header, bg=BG, fg=WHITE,
                              font=('Consolas', 12, 'bold'), justify='right')
        self.stats.pack(side='right')
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG,
                                highlightthickness=0)
        self.canvas.pack(padx=12)
        tk.Label(root, text='ARROWS / WASD  Move     SPACE  Pause     R  Restart',
                 bg=BG, fg=MUTED, font=('Consolas', 11), pady=13).pack()
        root.bind('<KeyPress>', self.on_key)
        root.protocol('WM_DELETE_WINDOW', self.close)
        self.reset()

    def reset(self):
        self.cancel_tick()
        x, y = COLS // 2, ROWS // 2
        self.snake = [(x, y), (x - 1, y), (x - 2, y)]
        self.direction = self.pending = (1, 0)
        self.turn_queued = False
        self.score = 0
        self.state = 'ready'
        self.food = self.new_food()
        self.draw()

    def new_food(self):
        occupied = set(self.snake)
        free = [(x, y) for y in range(ROWS) for x in range(COLS)
                if (x, y) not in occupied]
        return random.choice(free) if free else None

    def cancel_tick(self):
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None

    def schedule(self):
        self.cancel_tick()
        delay = max(55, 145 - (self.score // 30) * 12)
        self.job = self.root.after(delay, self.tick)

    def on_key(self, event):
        key = event.keysym
        if len(key) == 1:
            key = key.lower()
        if key == 'Escape':
            self.close()
        elif key == 'r':
            self.reset()
        elif key == 'space':
            if self.state in ('ready', 'paused'):
                self.state = 'playing'
                self.draw()
                self.schedule()
            elif self.state == 'playing':
                self.state = 'paused'
                self.cancel_tick()
                self.draw()
            elif self.state in ('lost', 'won'):
                self.reset()
        elif key in DIRECTIONS and self.state in ('ready', 'playing'):
            dx, dy = DIRECTIONS[key]
            if (dx, dy) != (-self.direction[0], -self.direction[1]) and not self.turn_queued:
                self.pending = (dx, dy)
                if self.pending != self.direction:
                    self.turn_queued = True
            if self.state == 'ready':
                self.state = 'playing'
                self.draw()
                self.schedule()

    def tick(self):
        self.job = None
        if self.state != 'playing':
            return
        self.direction = self.pending
        self.turn_queued = False
        x, y = self.snake[0]
        dx, dy = self.direction
        head = (x + dx, y + dy)
        eating = head == self.food
        # The tail vacates its cell this turn unless the snake grows.
        body = self.snake if eating else self.snake[:-1]
        if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS) or head in body:
            self.state = 'lost'
            self.draw()
            return
        self.snake.insert(0, head)
        if eating:
            self.score += 10
            self.best = max(self.best, self.score)
            self.food = self.new_food()
            if self.food is None:
                self.state = 'won'
                self.draw()
                return
        else:
            self.snake.pop()
        self.draw()
        self.schedule()

    def draw(self):
        c = self.canvas
        c.delete('all')
        for x in range(0, WIDTH, CELL):
            c.create_line(x, 0, x, HEIGHT, fill=GRID)
        for y in range(0, HEIGHT, CELL):
            c.create_line(0, y, WIDTH, y, fill=GRID)
        c.create_rectangle(1, 1, WIDTH - 1, HEIGHT - 1, outline='#2b4055')
        if self.food is not None:
            x, y = (v * CELL + CELL // 2 for v in self.food)
            c.create_oval(x-10, y-10, x+10, y+10, fill='#702a48', outline='')
            c.create_oval(x-6, y-6, x+6, y+6, fill=PINK, outline='')
            c.create_oval(x-3, y-4, x, y-1, fill='#ffc5d3', outline='')
        for i, (x, y) in reversed(list(enumerate(self.snake))):
            left, top = x * CELL, y * CELL
            c.create_rectangle(left+2, top+2, left+CELL-2, top+CELL-2,
                               fill=HEAD if i == 0 else GREEN, outline='')
            if i == 0:
                dx, dy = self.direction
                cx, cy = left+CELL/2, top+CELL/2
                for side in (-1, 1):
                    ex = cx + dx*5 + (-dy)*side*4
                    ey = cy + dy*5 + dx*side*4
                    c.create_oval(ex-2, ey-2, ex+2, ey+2, fill=BG, outline='')
        self.stats.config(text=f'SCORE {self.score:04d}   BEST {self.best:04d}\n'
                               f'LEVEL {self.score // 30 + 1:02d}')
        messages = {
            'ready': ('READY TO PLAY?', 'Press SPACE or an arrow key to start'),
            'paused': ('PAUSED', 'Press SPACE to resume'),
            'lost': ('GAME OVER', f'Final score: {self.score}  |  Press R to restart'),
            'won': ('YOU WIN!', f'Final score: {self.score}  |  Press R to restart'),
        }
        if self.state in messages:
            title, subtitle = messages[self.state]
            cx, cy = WIDTH // 2, HEIGHT // 2
            c.create_rectangle(45, cy-67, WIDTH-45, cy+67, fill=BG, outline=GREEN, width=2)
            c.create_text(cx, cy-20, text=title, fill=PINK if self.state == 'lost' else GREEN,
                          font=('Consolas', 27, 'bold'))
            c.create_text(cx, cy+28, text=subtitle, fill=WHITE, font=('Consolas', 12))

    def close(self):
        self.cancel_tick()
        self.root.destroy()


if __name__ == '__main__':
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()
