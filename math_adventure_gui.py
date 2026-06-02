import tkinter as tk
from tkinter import font as tkfont
import random

# ═══════════════════════════════════════════
#  الألوان والإعدادات
# ═══════════════════════════════════════════
BG       = "#1a1a2e"
CARD     = "#16213e"
ACCENT   = "#0f3460"
GREEN    = "#4ecca3"
YELLOW   = "#ffd460"
RED      = "#e94560"
WHITE    = "#eaeaea"
GRAY     = "#888888"

FONT_AR  = "Arial"   # يدعم العربية


# ═══════════════════════════════════════════
#  بيانات المراحل
# ═══════════════════════════════════════════
def make_level1():
    qs = []
    for _ in range(5):
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        op = random.choice(["+", "-"])
        if op == "-" and a < b:
            a, b = b, a
        ans = a + b if op == "+" else a - b
        qs.append((f"{a}  {op}  {b}  = ?", ans))
    return qs

def make_level2():
    qs = []
    for _ in range(5):
        a = random.randint(2, 10)
        b = random.randint(2, 10)
        qs.append((f"{a}  ×  {b}  = ?", a * b))
    return qs

def make_level3(name):
    pool = []
    a, b = random.randint(5, 15), random.randint(3, 10)
    pool.append((f"عند {name} {a} تفاحة، وأعطاه صديقه {b} تفاحة.\nكم عدد التفاح عند {name} الآن؟", a + b))

    a, b = random.randint(25, 35), random.randint(2, 8)
    pool.append((f"في الفصل {a} طالباً، وغاب {b} طلاب اليوم.\nكم عدد الطلاب الحاضرين؟", a - b))

    a, b = random.randint(3, 6), random.randint(5, 10)
    pool.append((f"عند {name} {a} علب أقلام، كل علبة تحتوي {b} أقلام.\nكم المجموع الكلي للأقلام؟", a * b))

    a, b = random.randint(50, 100), random.randint(10, 40)
    pool.append((f"ذهب {name} للتسوق ومعه {a} جنيه.\nاشترى كتاباً بـ {b} جنيه، كم تبقى معه؟", a - b))

    d = random.randint(2, 5)
    q = random.randint(3, 8)
    pool.append((f"أراد {name} توزيع {d*q} حلوى بالتساوي على {d} أصدقاء.\nكم حلوى يأخذ كل صديق؟", q))

    random.shuffle(pool)
    return pool


# ═══════════════════════════════════════════
#  التطبيق الرئيسي
# ═══════════════════════════════════════════
class MathGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎮 لعبة المغامرة الرياضية")
        self.geometry("680x520")
        self.resizable(False, False)
        self.configure(bg=BG)

        self.player_name = ""
        self.level       = 0          # 1, 2, 3
        self.q_index     = 0
        self.score       = [0, 0, 0]
        self.questions   = []

        self._build_fonts()
        self._show_welcome()

    # ── الخطوط ──────────────────────────────
    def _build_fonts(self):
        self.f_title  = tkfont.Font(family=FONT_AR, size=22, weight="bold")
        self.f_sub    = tkfont.Font(family=FONT_AR, size=14)
        self.f_q      = tkfont.Font(family=FONT_AR, size=18, weight="bold")
        self.f_btn    = tkfont.Font(family=FONT_AR, size=13, weight="bold")
        self.f_small  = tkfont.Font(family=FONT_AR, size=11)

    # ── مسح الشاشة ──────────────────────────
    def _clear(self):
        for w in self.winfo_children():
            w.destroy()

    # ── شريط العنوان ────────────────────────
    def _header(self, text, color=YELLOW):
        tk.Label(self, text=text, font=self.f_title,
                 bg=BG, fg=color).pack(pady=(28, 6))

    # ── بطاقة ملونة ─────────────────────────
    def _card(self, text, color=WHITE, size=14, pady=6):
        tk.Label(self, text=text, font=tkfont.Font(family=FONT_AR, size=size),
                 bg=CARD, fg=color, wraplength=560, justify="center",
                 padx=20, pady=12).pack(fill="x", padx=40, pady=pady)

    # ── زر ──────────────────────────────────
    def _btn(self, text, cmd, color=ACCENT, fg=WHITE, width=18):
        tk.Button(self, text=text, font=self.f_btn, bg=color, fg=fg,
                  activebackground=GREEN, activeforeground=BG,
                  relief="flat", cursor="hand2", width=width,
                  command=cmd).pack(pady=6)

    # ════════════════════════════════════════
    #  شاشة الترحيب
    # ════════════════════════════════════════
    def _show_welcome(self):
        self._clear()
        self._header("🎮 لعبة المغامرة الرياضية 🎮")
        self._card("مرحباً بك في عالم الأرقام!", YELLOW, 15, 4)

        tk.Frame(self, bg=BG, height=10).pack()

        tk.Label(self, text="ما اسمك؟", font=self.f_sub,
                 bg=BG, fg=WHITE).pack()

        self._name_var = tk.StringVar()
        entry = tk.Entry(self, textvariable=self._name_var,
                         font=tkfont.Font(family=FONT_AR, size=15),
                         width=20, justify="center",
                         bg=CARD, fg=WHITE, insertbackground=WHITE,
                         relief="flat")
        entry.pack(pady=8)
        entry.focus()
        entry.bind("<Return>", lambda e: self._start_game())

        self._btn("ابدأ اللعبة! 🚀", self._start_game, GREEN, BG)

    def _start_game(self):
        name = self._name_var.get().strip()
        self.player_name = name if name else "صديقي"
        self._start_level(1)

    # ════════════════════════════════════════
    #  بداية مرحلة
    # ════════════════════════════════════════
    LEVEL_INFO = {
        1: ("المرحلة 1: الجمع والطرح ➕➖",
            "ستحل 5 أسئلة جمع وطرح بأرقام من 1 إلى 20."),
        2: ("المرحلة 2: جداول الضرب ✖️",
            "ستحل 5 أسئلة من جداول الضرب من 2 إلى 10."),
        3: ("المرحلة 3: مسائل الحياة اليومية 🌍",
            "ستحل 5 مسائل من الحياة اليومية — فكّر جيداً!"),
    }

    def _start_level(self, lvl):
        self.level   = lvl
        self.q_index = 0

        if lvl == 1:
            self.questions = make_level1()
        elif lvl == 2:
            self.questions = make_level2()
        else:
            self.questions = make_level3(self.player_name)

        self._clear()
        title, desc = self.LEVEL_INFO[lvl]
        self._header(f"🌟 {title}", GREEN)
        self._card(f"مرحباً {self.player_name}!\n{desc}", WHITE, 13)
        self._btn("جاهز — ابدأ! ✅", self._show_question, GREEN, BG)

    # ════════════════════════════════════════
    #  سؤال
    # ════════════════════════════════════════
    def _show_question(self, feedback=None):
        if self.q_index >= len(self.questions):
            self._end_level()
            return

        self._clear()
        lvl_colors = {1: GREEN, 2: YELLOW, 3: "#c084fc"}
        color = lvl_colors[self.level]

        # شريط التقدم
        total = len(self.questions)
        done  = self.q_index
        bar_w = 560
        tk.Label(self, text=f"السؤال {done+1} / {total}",
                 font=self.f_small, bg=BG, fg=GRAY).pack(pady=(18, 2))

        bar_frame = tk.Frame(self, bg=GRAY, width=bar_w, height=10)
        bar_frame.pack(padx=40)
        bar_frame.pack_propagate(False)
        filled = int(bar_w * done / total)
        tk.Frame(bar_frame, bg=color, width=filled, height=10).place(x=0, y=0)

        # ردّ فعل على السؤال السابق
        if feedback == "correct":
            tk.Label(self, text="✅ إجابة صحيحة! 🌟",
                     font=self.f_sub, bg=BG, fg=GREEN).pack(pady=4)
        elif feedback == "wrong":
            tk.Label(self, text="❌ إجابة خاطئة، حاول في السؤال القادم!",
                     font=self.f_sub, bg=BG, fg=RED).pack(pady=4)
        else:
            tk.Frame(self, bg=BG, height=30).pack()

        # السؤال
        q_text, _ = self.questions[self.q_index]
        self._card(q_text, color, 17)

        tk.Frame(self, bg=BG, height=6).pack()

        # حقل الإجابة
        self._ans_var = tk.StringVar()
        entry = tk.Entry(self, textvariable=self._ans_var,
                         font=tkfont.Font(family=FONT_AR, size=18),
                         width=10, justify="center",
                         bg=CARD, fg=WHITE, insertbackground=WHITE,
                         relief="flat")
        entry.pack(pady=6)
        entry.focus()
        entry.bind("<Return>", lambda e: self._check_answer())

        self._btn("تحقق من الإجابة ✔", self._check_answer, ACCENT, WHITE)

    def _check_answer(self):
        _, correct = self.questions[self.q_index]
        try:
            ans = int(self._ans_var.get().strip())
        except ValueError:
            self._ans_var.set("")
            return

        if ans == correct:
            self.score[self.level - 1] += 1
            fb = "correct"
        else:
            # نعرض الجواب الصحيح لثانيتين
            self._show_wrong_answer(correct)
            return

        self.q_index += 1
        self._show_question(fb)

    def _show_wrong_answer(self, correct):
        """عرض الجواب الصحيح ثم الانتقال."""
        for w in self.winfo_children():
            w.destroy()

        tk.Frame(self, bg=BG, height=80).pack()
        tk.Label(self, text="❌ إجابة خاطئة!",
                 font=self.f_title, bg=BG, fg=RED).pack()
        tk.Label(self, text=f"الجواب الصحيح هو:  {correct}",
                 font=tkfont.Font(family=FONT_AR, size=20, weight="bold"),
                 bg=BG, fg=YELLOW).pack(pady=14)

        self.q_index += 1
        self.after(2200, lambda: self._show_question("wrong"))

    # ════════════════════════════════════════
    #  نهاية مرحلة
    # ════════════════════════════════════════
    def _end_level(self):
        self._clear()
        s = self.score[self.level - 1]
        q = len(self.questions)

        self._header(f"انتهت المرحلة {self.level}!", YELLOW)
        msg = "ممتاز! 🌟🌟" if s == q else ("جيد جداً! 💪" if s >= q//2 else "حاول أكثر! 📚")
        self._card(f"نتيجتك:  {s} / {q}   —   {msg}", GREEN, 16)

        if self.level < 3:
            self._btn(f"المرحلة {self.level+1} ➡", lambda: self._start_level(self.level + 1), GREEN, BG)
        else:
            self._btn("النتيجة النهائية 🏆", self._show_final, YELLOW, BG)

    # ════════════════════════════════════════
    #  النتيجة النهائية
    # ════════════════════════════════════════
    def _show_final(self):
        self._clear()
        self._header("🏆 النتيجة النهائية 🏆")

        total = sum(self.score)
        max_  = 15
        pct   = total / max_ * 100

        labels = ["المرحلة 1 – الجمع والطرح  ",
                  "المرحلة 2 – الضرب         ",
                  "المرحلة 3 – المسائل الكلامية"]
        colors = [GREEN, YELLOW, "#c084fc"]

        for i, (lbl, clr) in enumerate(zip(labels, colors)):
            s, q = self.score[i], 5
            bar = "█" * s + "░" * (q - s)
            tk.Label(self,
                     text=f"{lbl}:   {bar}   {s}/{q}",
                     font=tkfont.Font(family="Courier New", size=13, weight="bold"),
                     bg=BG, fg=clr).pack(pady=3)

        tk.Frame(self, bg=BG, height=8).pack()
        tk.Label(self, text=f"المجموع الكلي:  {total} / {max_}   ({pct:.0f}%)",
                 font=tkfont.Font(family=FONT_AR, size=15, weight="bold"),
                 bg=BG, fg=WHITE).pack(pady=4)

        if pct == 100:
            praise = "🏆 مثالي! أنت بطل الرياضيات! 🌟🌟🌟"
            clr = GREEN
        elif pct >= 80:
            praise = "🥇 ممتاز! استمر هكذا! 🌟🌟"
            clr = GREEN
        elif pct >= 60:
            praise = "👍 جيد جداً! التدريب يجعلك أفضل! 💪"
            clr = YELLOW
        else:
            praise = "💙 لا تستسلم! كل يوم تتحسن! 📚"
            clr = "#60a5fa"

        tk.Label(self, text=praise, font=self.f_sub, bg=BG, fg=clr).pack(pady=10)

        frame = tk.Frame(self, bg=BG)
        frame.pack(pady=6)
        tk.Button(frame, text="🔄 العب مجدداً", font=self.f_btn,
                  bg=ACCENT, fg=WHITE, relief="flat", cursor="hand2",
                  command=self._restart).pack(side="left", padx=8)
        tk.Button(frame, text="❌ خروج", font=self.f_btn,
                  bg=RED, fg=WHITE, relief="flat", cursor="hand2",
                  command=self.destroy).pack(side="left", padx=8)

    def _restart(self):
        self.score   = [0, 0, 0]
        self.level   = 0
        self.q_index = 0
        self._show_welcome()


# ═══════════════════════════════════════════
if __name__ == "__main__":
    app = MathGame()
    app.mainloop()
