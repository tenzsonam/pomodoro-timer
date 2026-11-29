import tkinter as tk

class CozyPomodoroApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Study Buddy")
        self.root.geometry("320x360")
        self.root.resizable(False, False)
        
        # Pastel color palette
        self.bg_color = "#FFF5F7"      # pink
        self.card_color = "#FFFFFF"    # white
        self.accent_color = "#FF8FA3"  # pink (different shade)
        self.text_color = "#594A4E"    # brown
        self.btn_hover = "#FFB3C1"

        self.root.configure(bg=self.bg_color)

        # Timer state (25 minutes in seconds)
        self.work_seconds = 25 * 60
        self.remaining = self.work_seconds
        self.running = False
        self.timer_id = None

        self.setup_ui()

    def setup_ui(self):
        # Title label
        self.title_label = tk.Label(
            self.root, text="✿ Cozy Focus Timer ✿",
            font=("Helvetica", 14, "bold"),
            bg=self.bg_color, fg=self.text_color
        )
        self.title_label.pack(pady=(20, 10))

        # Cute mascot face
        self.mascot_label = tk.Label(
            self.root, text="(｡•̀ᴗ-)✧",
            font=("Courier", 28, "bold"),
            bg=self.bg_color, fg=self.accent_color
        )
        self.mascot_label.pack(pady=5)

        self.status_label = tk.Label(
            self.root, text="Ready to focus?",
            font=("Helvetica", 11, "italic"),
            bg=self.bg_color, fg=self.text_color
        )
        self.status_label.pack(pady=(0, 15))

        # Timer display card
        self.timer_frame = tk.Frame(self.root, bg=self.card_color, padx=30, pady=15)
        self.timer_frame.pack(pady=5)

        self.time_label = tk.Label(
            self.timer_frame, text="25:00",
            font=("Helvetica", 36, "bold"),
            bg=self.card_color, fg=self.text_color
        )
        self.time_label.pack()

        # Buttons container
        btn_frame = tk.Frame(self.root, bg=self.bg_color)
        btn_frame.pack(pady=25)

        self.start_btn = tk.Button(
            btn_frame, text="Start", width=8,
            font=("Helvetica", 11, "bold"),
            bg=self.accent_color, fg="white",
            relief="flat", cursor="hand2",
            command=self.toggle_timer
        )
        self.start_btn.grid(row=0, column=0, padx=8)

        self.reset_btn = tk.Button(
            btn_frame, text="Reset", width=8,
            font=("Helvetica", 11, "bold"),
            bg="#E2ECE9", fg=self.text_color,
            relief="flat", cursor="hand2",
            command=self.reset_timer
        )
        self.reset_btn.grid(row=0, column=1, padx=8)

    def toggle_timer(self):
        if not self.running:
            self.running = True
            self.start_btn.config(text="Pause")
            self.mascot_label.config(text="(ง •̀_•́)ง")
            self.status_label.config(text="Stay focused, you can do it~")
            self.countdown()
        else:
            self.running = False
            self.start_btn.config(text="Resume")
            self.mascot_label.config(text="( ´ ω ` )")
            self.status_label.config(text="Taking a quick breather...")
            if self.timer_id:
                self.root.after_cancel(self.timer_id)

    def countdown(self):
        if self.running and self.remaining > 0:
            mins, secs = divmod(self.remaining, 60)
            self.time_label.config(text=f"{mins:02d}:{secs:02d}")
            self.remaining -= 1
            self.timer_id = self.root.after(1000, self.countdown)
        elif self.remaining == 0:
            self.running = False
            self.start_btn.config(text="Start")
            self.mascot_label.config(text="٩(◕‿◕｡)۶")
            self.status_label.config(text="Session complete! Time for tea~")

    def reset_timer(self):
        self.running = False
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        self.remaining = self.work_seconds
        self.time_label.config(text="25:00")
        self.start_btn.config(text="Start")
        self.mascot_label.config(text="(｡•̀ᴗ-)✧")
        self.status_label.config(text="Ready to focus?")

if __name__ == "__main__":
    root = tk.Tk()
    app = CozyPomodoroApp(root)
    root.mainloop()
