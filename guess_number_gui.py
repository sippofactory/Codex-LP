import random
import tkinter as tk


class NumberGuessingApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('キュート数あてゲーム')
        self.resizable(False, False)
        self.configure(padx=20, pady=16, bg='#fff5f7')

        title = tk.Label(self, text='キュンとかわいい数あて', font=('Helvetica', 16, 'bold'), bg='#fff5f7')
        title.grid(row=0, column=0, columnspan=3, pady=(0, 6))

        subtitle = tk.Label(
            self,
            text='1〜100の数字を予想して、ラブリーなヒントを集めよう！',
            font=('Helvetica', 10),
            bg='#fff5f7'
        )
        subtitle.grid(row=1, column=0, columnspan=3, pady=(0, 12))

        self.canvas = tk.Canvas(self, width=220, height=110, bg='#fffbd6', highlightthickness=0)
        self.canvas.grid(row=2, column=0, columnspan=3, pady=(0, 12))
        self.canvas.create_text(110, 55, text='まだ予想なし', font=('Helvetica', 14), fill='gray', tags='current')

        tk.Label(self, text='きょうの予想:', bg='#fff5f7').grid(row=3, column=0, sticky='e')
        self.entry = tk.Entry(self, width=8, justify='center')
        self.entry.grid(row=3, column=1)
        self.entry.focus()

        self.guess_button = tk.Button(self, text='予想する', command=self.check_guess, bg='#ff8fb1', fg='white')
        self.guess_button.grid(row=3, column=2, padx=(8, 0))

        self.feedback_var = tk.StringVar(value='まだ予想していません。')
        self.feedback = tk.Label(self, textvariable=self.feedback_var, fg='#d6578f', bg='#fff5f7')
        self.feedback.grid(row=4, column=0, columnspan=3, pady=(10, 0))

        self.attempts_var = tk.StringVar(value='試行回数: 0')
        tk.Label(self, textvariable=self.attempts_var, bg='#fff5f7').grid(row=5, column=0, columnspan=3, pady=(4, 0))

        self.restart_button = tk.Button(self, text='またあそぶ', command=self.reset_game, bg='#ffd1e8')
        self.restart_button.grid(row=6, column=0, columnspan=3, pady=(12, 0))

        self.reset_game()

    def reset_game(self):
        self.secret = random.randint(1, 100)
        self.attempts = 0
        self.feedback_var.set('新しいラブリーなゲームをスタート！')
        self.attempts_var.set('試行回数: 0')
        self.entry.delete(0, tk.END)
        self.entry.config(state='normal')
        self.guess_button.config(state='normal')
        self._draw_display('??')

    def check_guess(self):
        guess = self.entry.get().strip()
        if not guess:
            self.feedback_var.set('小さなハートから数字を入力してね。')
            return

        try:
            value = int(guess)
        except ValueError:
            self.feedback_var.set('数字だけを入れてくださいね。')
            self.entry.delete(0, tk.END)
            return

        self.attempts += 1
        self.attempts_var.set(f'試行回数: {self.attempts}')
        self._draw_display(str(value).zfill(3))

        if value < self.secret:
            self.feedback_var.set('もうちょっと大きいよ！♡')
        elif value > self.secret:
            self.feedback_var.set('ちょっぴり小さい数字だよ〜')
        else:
            self.feedback_var.set('おめでとう！ハートいっぱい！')
            self.entry.config(state='disabled')
            self.guess_button.config(state='disabled')
            self.attempts_var.set(f'試行回数: {self.attempts}（キラッ）')
            self._draw_display('💖')

    def _draw_display(self, value: str):
        self.canvas.delete('digit')
        self.canvas.delete('current')
        if value == '💖':
            self.canvas.create_text(110, 55, text='💖', font=('Helvetica', 48), tags='digit')
            return

        block_width = 52
        gap = 8
        total_width = len(value) * block_width + (len(value) - 1) * gap
        start_x = (220 - total_width) / 2

        for idx, char in enumerate(value):
            x0 = start_x + idx * (block_width + gap)
            y0 = 20
            x1 = x0 + block_width
            y1 = 90
            self.canvas.create_oval(
                x0,
                y0,
                x1,
                y1,
                fill='#ffe6f2',
                outline='#ff9cc6',
                width=2,
                tags='digit'
            )
            self.canvas.create_text(
                (x0 + x1) / 2,
                (y0 + y1) / 2,
                text=char,
                font=('Helvetica', 28, 'bold'),
                fill='#d6336c',
                tags='digit'
            )


if __name__ == '__main__':
    NumberGuessingApp().mainloop()
