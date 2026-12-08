import math
import tkinter as tk

root = tk.Tk()
root.title("بحبك بكل لغات العالم - I love you")

WIDTH = 740
HEIGHT = 660
BG_COLOR = "#0c0c10"
CARD_COLOR = "#16161e"
BORDER_COLOR = "#2a1824"
MUTED_COLOR = "#9a96a6"
ERROR_COLOR = "#ff2a55"
SUCCESS_COLOR = "#ff758f"
HEART_COLORS = ["#ff2a55", "#ff4d6d", "#ff758f", "#ff8fa3", "#e01e37"]
TEXT_COLOR = "#ffffff"
ACCENT_COLOR = "#ff4d6d"

PASSWORD_VALUE = "Hammouda"
BIRTHDATE_VALUE = "6/1/2013"

LOVE_WORDS = [
    "I love you",
    "Je t'aime",
    "Te amo",
    "Ti amo",
    "Ich liebe dich",
    "Eu te amo",
    "Я тебя люблю",
    "愛してる",
    "사랑해",
    "Seni seviyorum",
    "Ik hou van jou",
    "Jag älskar dig",
]

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG_COLOR, highlightthickness=0)
canvas.pack()

cx = WIDTH // 2
cy = HEIGHT // 2 - 15
scale = 16

animation_job = None
scan_job = None
scan_progress = 0
is_scanning = False
active_entry = None
active_button = None


def clear_screen():
    global animation_job, scan_job, is_scanning, active_entry, active_button
    if animation_job is not None:
        root.after_cancel(animation_job)
        animation_job = None
    if scan_job is not None:
        root.after_cancel(scan_job)
        scan_job = None
    is_scanning = False
    active_entry = None
    active_button = None
    canvas.delete("all")
    canvas.config(cursor="")


def draw_header(step_text, title_text, subtitle_text):
    canvas.create_text(
        WIDTH // 2,
        115,
        text=step_text,
        fill=ACCENT_COLOR,
        font=("Arial", 13, "bold"),
    )
    canvas.create_text(
        WIDTH // 2,
        155,
        text=title_text,
        fill=TEXT_COLOR,
        font=("Arial", 28, "bold"),
    )
    canvas.create_text(
        WIDTH // 2,
        195,
        text=subtitle_text,
        fill=MUTED_COLOR,
        font=("Arial", 13),
    )


def create_styled_entry(y_pos, show_char=""):
    canvas.create_rectangle(
        WIDTH // 2 - 170,
        y_pos - 24,
        WIDTH // 2 + 170,
        y_pos + 24,
        fill=CARD_COLOR,
        outline=ACCENT_COLOR,
        width=2,
    )
    entry = tk.Entry(
        root,
        justify="center",
        font=("Arial", 16, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR,
        insertbackground=ACCENT_COLOR,
        relief="flat",
        bd=0,
        show=show_char,
    )
    canvas.create_window(WIDTH // 2, y_pos, width=320, height=36, window=entry)
    entry.focus_set()
    return entry


def create_action_button(y_pos, label, command):
    btn = tk.Button(
        root,
        text=label,
        font=("Arial", 14, "bold"),
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        activebackground="#e01e37",
        activeforeground=TEXT_COLOR,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=32,
        pady=10,
        command=command,
    )
    canvas.create_window(WIDTH // 2, y_pos, window=btn)
    return btn


# ---------------------------------------------------------
# المرحلة 1: شاشة كلمة المرور (Hammouda)
# ---------------------------------------------------------
def show_password_screen():
    clear_screen()
    draw_header(
        "الخطوة 1 من 3 • التحقق الأمني",
        "أدخل كلمة المرور",
        "اكتب كلمة المرور للمتابعة إلى البصمة",
    )

    entry = create_styled_entry(285, show_char="*")
    error_id = canvas.create_text(
        WIDTH // 2,
        335,
        text="",
        fill=ERROR_COLOR,
        font=("Arial", 12, "bold"),
    )

    def check_password(_event=None):
        entered = entry.get().strip()
        if entered == PASSWORD_VALUE:
            show_fingerprint_screen()
        else:
            canvas.itemconfig(error_id, text="كلمة المرور غير صحيحة، حاول مرة أخرى")
            entry.delete(0, tk.END)

    entry.bind("<Return>", check_password)
    create_action_button(400, "تأكيد كلمة المرور", check_password)


# ---------------------------------------------------------
# المرحلة 2: شاشة البصمة بالماوس أو اللمس
# ---------------------------------------------------------
def show_fingerprint_screen():
    global scan_progress, is_scanning
    clear_screen()
    scan_progress = 0
    is_scanning = False

    draw_header(
        "الخطوة 2 من 3 • التحقق بالبصمة",
        "ضع إصبعك أو الماوس على البصمة",
        "اضغط مع الاستمرار بالماوس فوق البصمة لإتمام المسح",
    )

    fx = WIDTH // 2
    fy = 335

    # دوائر تحاكي شكل البصمة
    radii = [78, 63, 48, 33, 18]
    for idx, r in enumerate(radii):
        start_ang = (idx * 35) % 360
        canvas.create_arc(
            fx - r,
            fy - r,
            fx + r,
            fy + r,
            start=start_ang,
            extent=295,
            style="arc",
            outline=ACCENT_COLOR if idx % 2 == 0 else HEART_COLORS[2],
            width=3,
            tags="fp_area",
        )

    # حلقة تقدم المسح الخارجية
    progress_arc = canvas.create_arc(
        fx - 92,
        fy - 92,
        fx + 92,
        fy + 92,
        start=90,
        extent=0,
        style="arc",
        outline=SUCCESS_COLOR,
        width=5,
        tags="fp_area",
    )

    # منطقة شفافة تسهل التقاط الماوس والضغط
    canvas.create_oval(
        fx - 92,
        fy - 92,
        fx + 92,
        fy + 92,
        fill="",
        outline=BORDER_COLOR,
        width=2,
        tags="fp_area",
    )

    status_id = canvas.create_text(
        WIDTH // 2,
        465,
        text="0% • اضغط بالماوس على البصمة للتحقق",
        fill=MUTED_COLOR,
        font=("Arial", 13, "bold"),
    )

    def update_scan():
        global scan_progress, scan_job, is_scanning
        if not is_scanning:
            return

        scan_progress += 4
        if scan_progress > 100:
            scan_progress = 100

        extent_angle = -(scan_progress / 100) * 360
        canvas.itemconfig(progress_arc, extent=extent_angle)
        canvas.itemconfig(
            status_id,
            text=f"جاري قراءة البصمة... {scan_progress}%",
            fill=SUCCESS_COLOR,
        )

        if scan_progress >= 100:
            is_scanning = False
            canvas.itemconfig(
                status_id,
                text="تم التحقق من البصمة بنجاح ✓",
                fill=SUCCESS_COLOR,
            )
            scan_job = root.after(450, show_birthdate_screen)
        else:
            scan_job = root.after(35, update_scan)

    def start_scan(_event=None):
        global is_scanning, scan_job
        if scan_progress >= 100:
            return
        if scan_job is not None:
            root.after_cancel(scan_job)
            scan_job = None
        is_scanning = True
        update_scan()

    def stop_scan(_event=None):
        global is_scanning, scan_progress, scan_job
        if scan_progress >= 100:
            return
        is_scanning = False
        if scan_job is not None:
            root.after_cancel(scan_job)
            scan_job = None
        scan_progress = 0
        canvas.itemconfig(progress_arc, extent=0)
        canvas.itemconfig(
            status_id,
            text="انقطع المسح! اضغط باستمرار على البصمة",
            fill=ERROR_COLOR,
        )

    canvas.tag_bind("fp_area", "<ButtonPress-1>", start_scan)
    canvas.tag_bind("fp_area", "<ButtonRelease-1>", stop_scan)
    canvas.tag_bind("fp_area", "<Leave>", stop_scan)
    canvas.tag_bind("fp_area", "<Enter>", lambda _event: canvas.config(cursor="hand2"))


# ---------------------------------------------------------
# المرحلة 3: شاشة تاريخ الميلاد (6/1/2013)
# ---------------------------------------------------------
def show_birthdate_screen():
    clear_screen()
    draw_header(
        "الخطوة 3 من 3 • تأكيد الهوية",
        "أدخل تاريخ الميلاد",
        "اكتب تاريخ الميلاد بالصيغة المطلوبة: 6/1/2013",
    )

    entry = create_styled_entry(285)
    entry.insert(0, "")
    error_id = canvas.create_text(
        WIDTH // 2,
        335,
        text="",
        fill=ERROR_COLOR,
        font=("Arial", 12, "bold"),
    )

    def check_birthdate(_event=None):
        entered = entry.get().strip()
        if entered == BIRTHDATE_VALUE:
            show_question_screen()
        else:
            canvas.itemconfig(
                error_id,
                text="تاريخ الميلاد غير صحيح، اكتب 6/1/2013",
            )

    entry.bind("<Return>", check_birthdate)
    create_action_button(400, "دخول", check_birthdate)


# ---------------------------------------------------------
# شاشة الكود الأصلية: "انت جاهز؟" ثم رسم القلب
# ---------------------------------------------------------
def heart_x(t):
    return 16 * (math.sin(t) ** 3)


def heart_y(t):
    return -(
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )


def build_heart_points():
    points = []
    word_idx = 0

    total_points = 72
    for i in range(total_points):
        t = (2 * math.pi * i) / total_points
        x = cx + heart_x(t) * scale
        y = cy + heart_y(t) * scale
        color = HEART_COLORS[i % len(HEART_COLORS)]
        word = LOVE_WORDS[word_idx % len(LOVE_WORDS)]
        word_idx += 1
        points.append((x, y, word, color, ("Arial", 10, "bold")))

    inner_points = 36
    inner_scale = 12.2
    for j in range(inner_points):
        t = (2 * math.pi * j) / inner_points
        x = cx + heart_x(t) * inner_scale
        y = cy + heart_y(t) * inner_scale
        word = LOVE_WORDS[word_idx % len(LOVE_WORDS)]
        word_idx += 1
        points.append((x, y, word, "#c9184a", ("Arial", 8, "bold")))

    return points


def draw_center_text():
    canvas.create_text(
        cx + 2,
        cy + 12,
        text="I love you",
        fill="#3a0d1b",
        font=("Arial", 36, "bold"),
    )

    canvas.create_text(
        cx,
        cy + 10,
        text="I love you",
        fill=TEXT_COLOR,
        font=("Arial", 36, "bold"),
    )

    canvas.create_line(
        cx - 75,
        cy + 38,
        cx + 75,
        cy + 38,
        fill=ACCENT_COLOR,
        width=2,
    )


def start_heart_assembly():
    global animation_job
    if animation_job is not None:
        root.after_cancel(animation_job)
        animation_job = None

    canvas.delete("all")
    canvas.create_oval(
        cx - 270,
        cy - 260,
        cx + 270,
        cy + 260,
        outline="#221520",
        width=2,
    )

    points = build_heart_points()

    def step(index=0):
        global animation_job
        if index < len(points):
            x, y, word, color, font_style = points[index]
            canvas.create_text(
                x,
                y,
                text=word,
                fill=color,
                font=font_style,
            )
            animation_job = root.after(22, step, index + 1)
        else:
            animation_job = None
            draw_center_text()

    step(0)


def show_question_screen():
    clear_screen()

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 - 45,
        text="انت جاهز؟",
        fill=TEXT_COLOR,
        font=("Arial", 36, "bold"),
    )

    btn_id = canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 32,
        text="يلا بينا",
        fill=ACCENT_COLOR,
        font=("Arial", 28, "bold", "underline"),
    )

    canvas.tag_bind(btn_id, "<Button-1>", lambda _event: start_heart_assembly())
    canvas.tag_bind(btn_id, "<Enter>", lambda _event: canvas.config(cursor="hand2"))
    canvas.tag_bind(btn_id, "<Leave>", lambda _event: canvas.config(cursor=""))


show_password_screen()
root.mainloop()