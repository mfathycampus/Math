import random
import time
import os

# ألوان الطرفية
RED     = '\033[91m'
GREEN   = '\033[92m'
YELLOW  = '\033[93m'
BLUE    = '\033[94m'
MAGENTA = '\033[95m'
CYAN    = '\033[96m'
WHITE   = '\033[97m'
RESET   = '\033[0m'
BOLD    = '\033[1m'

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input(f"\n{YELLOW}اضغط Enter للمتابعة...{RESET}")

def print_banner():
    print(f"""{CYAN}{BOLD}
╔══════════════════════════════════════════════╗
║       🎮  لعبة المغامرة الرياضية  🎮        ║
║          مرحباً بك في عالم الأرقام!         ║
╚══════════════════════════════════════════════╝
{RESET}""")

def print_level_header(num, title, color=YELLOW):
    print(f"""\n{color}{BOLD}
┌──────────────────────────────────────┐
│   🌟  المرحلة {num}: {title:<22}  │
└──────────────────────────────────────┘{RESET}""")

def ask_question(prompt, correct):
    """اسأل سؤالاً وأرجع True إذا كانت الإجابة صحيحة."""
    try:
        answer = int(input(f"{YELLOW}إجابتك: {RESET}"))
    except ValueError:
        print(f"{RED}❌ أدخل رقماً فقط! الجواب كان: {correct}{RESET}")
        return False

    if answer == correct:
        msgs = ["✅ ممتاز! 🌟", "✅ رائع! 🎉", "✅ أحسنت! 💪", "✅ صحيح تماماً! ⭐"]
        print(f"{GREEN}{BOLD}{random.choice(msgs)}{RESET}")
        return True
    else:
        print(f"{RED}❌ خطأ! الجواب الصحيح هو: {BOLD}{correct}{RESET}")
        return False

# ──────────────────────────────────────────
#  المرحلة 1: الجمع والطرح (أرقام 1-20)
# ──────────────────────────────────────────
def level_1(name):
    print_level_header(1, "الجمع والطرح", GREEN)
    print(f"{WHITE}مرحباً {CYAN}{name}{WHITE}! سنجمع ونطرح أرقاماً من 1 إلى 20.{RESET}")
    print(f"{WHITE}📌 لديك {BOLD}5 أسئلة{RESET}{WHITE} — حاول تجيب كلهم صح!{RESET}")
    pause()

    score = 0
    for i in range(5):
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        op = random.choice(['+', '-'])
        if op == '-' and a < b:
            a, b = b, a
        correct = a + b if op == '+' else a - b

        print(f"\n{CYAN}السؤال {i+1}/5:{RESET}")
        print(f"{BOLD}{WHITE}  {a}  {op}  {b}  =  ?{RESET}")
        if ask_question("", correct):
            score += 1
        time.sleep(0.8)

    return score, 5

# ──────────────────────────────────────────
#  المرحلة 2: الضرب (جداول 2 إلى 10)
# ──────────────────────────────────────────
def level_2(name):
    print_level_header(2, "جداول الضرب", YELLOW)
    print(f"{WHITE}أحسنت {CYAN}{name}{WHITE}! الآن نتحدى مع جداول الضرب.{RESET}")
    print(f"{WHITE}📌 لديك {BOLD}5 أسئلة{RESET}{WHITE} من جداول 2 حتى 10.{RESET}")
    pause()

    score = 0
    for i in range(5):
        a = random.randint(2, 10)
        b = random.randint(2, 10)
        correct = a * b

        print(f"\n{CYAN}السؤال {i+1}/5:{RESET}")
        print(f"{BOLD}{WHITE}  {a}  ×  {b}  =  ?{RESET}")
        if ask_question("", correct):
            score += 1
        time.sleep(0.8)

    return score, 5

# ──────────────────────────────────────────
#  المرحلة 3: مسائل الحياة اليومية
# ──────────────────────────────────────────
def build_problems(name):
    """أنشئ 5 مسائل كلامية عشوائية."""
    problems = []

    # مسألة 1: جمع (تفاح)
    a, b = random.randint(5, 15), random.randint(3, 10)
    problems.append((
        f"عند {name} {a} تفاحة، وأعطاه صديقه {b} تفاحة أخرى.\n"
        f"   كم عدد التفاح عند {name} الآن؟",
        a + b
    ))

    # مسألة 2: طرح (فصل دراسي)
    a, b = random.randint(25, 35), random.randint(2, 8)
    problems.append((
        f"في الفصل {a} طالباً، وغاب {b} طلاب اليوم.\n"
        f"   كم عدد الطلاب الحاضرين؟",
        a - b
    ))

    # مسألة 3: ضرب (علب أقلام)
    a, b = random.randint(3, 6), random.randint(5, 10)
    problems.append((
        f"عند {name} {a} علبة أقلام، وكل علبة تحتوي {b} أقلام.\n"
        f"   كم المجموع الكلي للأقلام؟",
        a * b
    ))

    # مسألة 4: طرح (مصروف)
    a, b = random.randint(50, 100), random.randint(10, 40)
    problems.append((
        f"ذهب {name} للتسوق ومعه {a} جنيه.\n"
        f"   اشترى كتاباً بـ {b} جنيه، كم تبقى معه؟",
        a - b
    ))

    # مسألة 5: قسمة (توزيع حلوى) — نضمن أن النتيجة عدد صحيح
    divisor = random.randint(2, 5)
    quotient = random.randint(3, 8)
    total = divisor * quotient
    problems.append((
        f"أراد {name} توزيع {total} حلوى بالتساوي على {divisor} أصدقاء.\n"
        f"   كم حلوى يأخذ كل صديق؟",
        quotient
    ))

    random.shuffle(problems)
    return problems

def level_3(name):
    print_level_header(3, "مسائل الحياة اليومية", MAGENTA)
    print(f"{WHITE}رائع {CYAN}{name}{WHITE}! المرحلة الأخيرة والأصعب.{RESET}")
    print(f"{WHITE}📌 ستحل {BOLD}5 مسائل{RESET}{WHITE} من واقع الحياة — فكّر جيداً قبل الإجابة!{RESET}")
    pause()

    score = 0
    problems = build_problems(name)
    for i, (text, correct) in enumerate(problems):
        print(f"\n{CYAN}السؤال {i+1}/5:{RESET}")
        print(f"{BOLD}{WHITE}  {text}{RESET}")
        if ask_question("", correct):
            score += 1
        time.sleep(0.8)

    return score, 5

# ──────────────────────────────────────────
#  النتيجة النهائية
# ──────────────────────────────────────────
def show_results(name, scores):
    total   = sum(s for s, _ in scores)
    maximum = sum(q for _, q in scores)
    pct     = total / maximum * 100

    print(f"""\n{MAGENTA}{BOLD}
╔══════════════════════════════════════════════╗
║           🏆  النتيجة النهائية  🏆           ║
╚══════════════════════════════════════════════╝{RESET}""")

    labels = ["المرحلة 1 – الجمع والطرح   ",
              "المرحلة 2 – الضرب          ",
              "المرحلة 3 – المسائل الكلامية"]
    for label, (s, q) in zip(labels, scores):
        bar = "█" * s + "░" * (q - s)
        color = GREEN if s == q else (YELLOW if s >= q // 2 else RED)
        print(f"  {WHITE}{label}: {color}{bar}  {s}/{q}{RESET}")

    print(f"\n  {YELLOW}{BOLD}مجموعك الكلي: {total}/{maximum}  ({pct:.0f}%){RESET}")

    if pct == 100:
        print(f"\n{GREEN}{BOLD}🏆 مثالي! أنت بطل الرياضيات! 🌟🌟🌟{RESET}")
    elif pct >= 80:
        print(f"\n{GREEN}{BOLD}🥇 ممتاز! استمر هكذا! 🌟🌟{RESET}")
    elif pct >= 60:
        print(f"\n{YELLOW}{BOLD}👍 جيد جداً! التدريب يجعلك أفضل! 💪{RESET}")
    else:
        print(f"\n{CYAN}{BOLD}💙 لا تستسلم! كل يوم تتحسن! 📚{RESET}")

    print(f"\n{CYAN}شكراً لك {BOLD}{name}{RESET}{CYAN} على اللعب! إلى اللقاء! 👋{RESET}\n")

# ──────────────────────────────────────────
#  الدالة الرئيسية
# ──────────────────────────────────────────
def main():
    clear()
    print_banner()

    print(f"{CYAN}ما اسمك؟ {RESET}", end="")
    name = input().strip() or "صديقي"

    clear()
    print_banner()
    print(f"\n{GREEN}{BOLD}مرحباً {name}! 🚀 لنبدأ المغامرة...{RESET}\n")
    time.sleep(1.2)

    scores = []

    clear()
    s1, q1 = level_1(name)
    scores.append((s1, q1))
    print(f"\n{YELLOW}✔ نتيجة المرحلة 1: {s1}/{q1}{RESET}")
    time.sleep(1.5)

    clear()
    s2, q2 = level_2(name)
    scores.append((s2, q2))
    print(f"\n{YELLOW}✔ نتيجة المرحلة 2: {s2}/{q2}{RESET}")
    time.sleep(1.5)

    clear()
    s3, q3 = level_3(name)
    scores.append((s3, q3))
    print(f"\n{YELLOW}✔ نتيجة المرحلة 3: {s3}/{q3}{RESET}")
    time.sleep(1.5)

    clear()
    show_results(name, scores)

if __name__ == "__main__":
    main()
