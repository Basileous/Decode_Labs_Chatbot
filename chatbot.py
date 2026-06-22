
# ============================================================
#  DecodeLabs — Project 1: Rule-Based AI Chatbot with GUI
#  Built with Python's built-in tkinter library
#  Step-by-step, fully commented for learning
# ============================================================

# ── STEP 1: IMPORT LIBRARIES ────────────────────────────────
# tkinter  → Python's built-in GUI library (no install needed)
# datetime → to show timestamp on each message
import tkinter as tk
from tkinter import scrolledtext
import datetime


# ── STEP 2: THE KNOWLEDGE BASE (Dictionary / Hash Map) ──────
# This is the brain of the chatbot.
# Key   = what the user types (after sanitization)
# Value = what the bot replies
responses = {
    # Greetings
    'hello':        'Hello! Welcome to DecodeLabs Chatbot! 👋',
    'hi':           'Hey there! How can I assist you today?',
    'hey':          'Hey! Ready to help you learn AI!',
    'good morning': 'Good morning! Hope you have a productive day! ☀️',
    'good evening': 'Good evening! Still coding? 🌙',

    # Help & Info
    'help':         'I can answer: hello, ai, python, project, dictionary, loop, decodelabs, joke, time, bye.',
    'what can you do': 'I can chat, explain AI concepts, and tell jokes! Type "help" for all commands.',

    # About AI & Project
    'ai':           'Artificial Intelligence makes machines simulate intelligent behavior. You are building rule-based AI right now!',
    'artificial intelligence': 'AI is the simulation of human intelligence in machines. This chatbot is your first AI project!',
    'python':       'Python is the most popular language for AI. Simple syntax, powerful libraries like pandas, NumPy, and TensorFlow.',
    'project':      'Project 1 is the Rule-Based AI Chatbot — your foundation at DecodeLabs. Complete it to unlock future projects!',
    'chatbot':      'A chatbot simulates human conversation. This one uses a Python dictionary for instant O(1) lookups!',
    'dictionary':   'A Python dict maps keys to values in O(1) time — much faster than if-elif chains which are O(n).',
    'loop':         'The while True loop is the heartbeat of this chatbot. It runs forever until you type "exit" — the kill command!',
    'decodelabs':   'DecodeLabs is your industrial training hub. Build real projects, earn badges, and grow your portfolio!',
    'ipo':          'IPO = Input → Process → Output. Every program follows this model: get input, process it, give output!',

    # Fun
    'joke':         'Why do programmers prefer dark mode? Because light attracts bugs! 🐛',
    'another joke': 'Why did the Python programmer get glasses? Because they couldn\'t C! 👓',
    'time':         f'The current time is {datetime.datetime.now().strftime("%H:%M:%S")} ⏰',
    'date':         f'Today is {datetime.datetime.now().strftime("%A, %B %d, %Y")} 📅',

    # Farewells & Thanks
    'bye':          'Goodbye! Keep building amazing things! 🚀',
    'goodbye':      'See you next time! Happy coding! 👋',
    'thanks':       'You\'re welcome! Keep learning! 😊',
    'thank you':    'My pleasure! That\'s what I\'m here for! 🤝',
}


# ── STEP 3: SANITIZATION FUNCTION ───────────────────────────
# Cleans raw user input so "HELLO", " Hello ", "HeLLo"
# all become "hello" before dictionary lookup
def sanitize(raw_input):
    return raw_input.lower().strip()


# ── STEP 4: RESPONSE FUNCTION ───────────────────────────────
# Looks up the cleaned input in the dictionary.
# If not found, returns a friendly fallback message.
def get_response(clean_input):
    return responses.get(
        clean_input,
        "I don't understand that yet 🤔 Try typing 'help' to see what I know!"
    )


# ── STEP 5: THE MAIN GUI APPLICATION CLASS ──────────────────
# We wrap everything inside a class to keep the code organized.
# This is the professional way to build GUI apps in Python.

class ChatbotGUI:

    def __init__(self, root):
        """
        __init__ runs automatically when we create the ChatbotGUI object.
        'root' is the main tkinter window passed in from outside.
        """
        self.root = root
        self.root.title("DecodeLabs AI Chatbot — Project 1")
        self.root.geometry("700x600")
        self.root.minsize(500, 450)
        self.root.configure(bg="#0f1117")

        # Track whether the chatbot is active (not exited)
        self.is_active = True

        # Build all the visual components
        self._build_header()
        self._build_chat_area()
        self._build_input_area()
        self._build_quick_buttons()

        # Show the welcome message when the app starts
        self._show_welcome()

        # Focus the input box so user can type immediately
        self.input_field.focus()


    # ── STEP 5a: HEADER BAR ─────────────────────────────────
    def _build_header(self):
        """Top bar showing bot name and status"""
        header = tk.Frame(self.root, bg="#181c27", pady=10)
        header.pack(fill=tk.X)

        # Green dot (online indicator)
        dot = tk.Label(header, text="●", fg="#00d4a1", bg="#181c27", font=("Arial", 10))
        dot.pack(side=tk.LEFT, padx=(16, 6))

        # Bot name
        title = tk.Label(
            header,
            text="DecodeLabs AI Chatbot",
            fg="#e8ecf4",
            bg="#181c27",
            font=("Arial", 13, "bold")
        )
        title.pack(side=tk.LEFT)

        # Status badge on the right
        self.status_label = tk.Label(
            header,
            text="● while True: running",
            fg="#00d4a1",
            bg="#181c27",
            font=("Courier", 10)
        )
        self.status_label.pack(side=tk.RIGHT, padx=16)


    # ── STEP 5b: CHAT DISPLAY AREA ──────────────────────────
    def _build_chat_area(self):
        """
        ScrolledText widget = a text box with a scrollbar built in.
        This is where all messages appear.
        """
        chat_frame = tk.Frame(self.root, bg="#0f1117")
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(8, 4))

        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,           # wrap long lines at word boundaries
            state=tk.DISABLED,      # start as read-only (user can't edit it)
            bg="#12151f",           # dark background
            fg="#e8ecf4",           # light text
            font=("Arial", 12),
            padx=14,
            pady=10,
            bd=0,
            relief=tk.FLAT,
            cursor="arrow"
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)

        # ── COLOR TAGS for different message types ──
        # These let us style different parts of the text differently
        self.chat_display.tag_config(
            "bot_name",
            foreground="#00d4a1",       # teal for bot name
            font=("Arial", 11, "bold")
        )
        self.chat_display.tag_config(
            "bot_msg",
            foreground="#e8ecf4",       # white for bot message
            font=("Arial", 12),
            lmargin1=20, lmargin2=20    # indent the message
        )
        self.chat_display.tag_config(
            "user_name",
            foreground="#93b4f5",       # blue for user name
            font=("Arial", 11, "bold")
        )
        self.chat_display.tag_config(
            "user_msg",
            foreground="#c8d8ff",       # light blue for user message
            font=("Arial", 12),
            lmargin1=20, lmargin2=20
        )
        self.chat_display.tag_config(
            "timestamp",
            foreground="#3a4060",       # dark gray for timestamp
            font=("Arial", 9)
        )
        self.chat_display.tag_config(
            "trace",
            foreground="#3a4060",       # gray for trace info
            font=("Courier", 10),
            lmargin1=20, lmargin2=20
        )
        self.chat_display.tag_config(
            "separator",
            foreground="#1e2335"
        )
        self.chat_display.tag_config(
            "system",
            foreground="#5a6278",
            font=("Courier", 10),
            justify=tk.CENTER
        )


    # ── STEP 5c: INPUT AREA ─────────────────────────────────
    def _build_input_area(self):
        """Bottom bar with text input field and Send button"""
        input_frame = tk.Frame(self.root, bg="#181c27", pady=10)
        input_frame.pack(fill=tk.X, padx=12, pady=(4, 4))

        # Text input field
        self.input_field = tk.Entry(
            input_frame,
            bg="#1e2335",
            fg="#e8ecf4",
            font=("Arial", 13),
            bd=0,
            relief=tk.FLAT,
            insertbackground="#00d4a1",     # cursor color
            highlightthickness=1,
            highlightcolor="#00d4a1",
            highlightbackground="#2a2f45"
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 8))

        # Pressing Enter = same as clicking Send
        self.input_field.bind("<Return>", lambda event: self.send_message())

        # Send button
        self.send_button = tk.Button(
            input_frame,
            text="Send →",
            command=self.send_message,
            bg="#0a2d25",
            fg="#00d4a1",
            font=("Arial", 12, "bold"),
            bd=0,
            padx=16,
            pady=8,
            cursor="hand2",             # hand cursor on hover
            activebackground="#00d4a1",
            activeforeground="#000000",
            relief=tk.FLAT
        )
        self.send_button.pack(side=tk.RIGHT)


    # ── STEP 5d: QUICK BUTTONS ──────────────────────────────
    def _build_quick_buttons(self):
        """Row of clickable shortcut buttons at the bottom"""
        btn_frame = tk.Frame(self.root, bg="#0f1117", pady=6)
        btn_frame.pack(fill=tk.X, padx=12, pady=(0, 8))

        label = tk.Label(
            btn_frame,
            text="Quick:",
            fg="#3a4060",
            bg="#0f1117",
            font=("Arial", 10)
        )
        label.pack(side=tk.LEFT, padx=(0, 8))

        # List of quick-send buttons
        quick_commands = ["hello", "help", "ai", "python", "joke", "project", "bye"]

        for cmd in quick_commands:
            btn = tk.Button(
                btn_frame,
                text=f'"{cmd}"',
                command=lambda c=cmd: self._quick_send(c),  # lambda captures c
                bg="#1e2335",
                fg="#8b93a8",
                font=("Courier", 10),
                bd=0,
                padx=10,
                pady=4,
                cursor="hand2",
                activebackground="#2a3550",
                activeforeground="#93b4f5",
                relief=tk.FLAT
            )
            btn.pack(side=tk.LEFT, padx=3)


    # ── STEP 6: DISPLAY A MESSAGE IN THE CHAT ───────────────
    def _display_message(self, sender, message, raw=None, clean=None, found=None):
        """
        Adds a message to the chat display window.
        sender = "bot" or "user"
        message = the text to show
        raw, clean, found = trace info (shows how the bot processed input)
        """
        # Enable editing temporarily so we can insert text
        self.chat_display.config(state=tk.NORMAL)

        # Timestamp
        now = datetime.datetime.now().strftime("%H:%M")

        if sender == "bot":
            self.chat_display.insert(tk.END, f"\n  🤖 DecoBot  ", "bot_name")
            self.chat_display.insert(tk.END, f"{now}\n", "timestamp")
            self.chat_display.insert(tk.END, f"  {message}\n", "bot_msg")

            # Show trace info (the white-box principle — fully traceable!)
            if raw is not None:
                found_text = "KEY FOUND ✓" if found else "NOT FOUND → fallback"
                self.chat_display.insert(
                    tk.END,
                    f'  // raw: "{raw}" → clean: "{clean}" → {found_text}\n',
                    "trace"
                )

        elif sender == "user":
            self.chat_display.insert(tk.END, f"\n  👤 You  ", "user_name")
            self.chat_display.insert(tk.END, f"{now}\n", "timestamp")
            self.chat_display.insert(tk.END, f"  {message}\n", "user_msg")

        elif sender == "system":
            self.chat_display.insert(tk.END, f"\n  {message}\n", "system")

        # Lock editing again (users shouldn't type here)
        self.chat_display.config(state=tk.DISABLED)

        # Auto-scroll to the newest message
        self.chat_display.see(tk.END)


    # ── STEP 7: SEND A MESSAGE (THE CORE LOGIC) ─────────────
    def send_message(self):
        """
        This runs every time the user presses Enter or clicks Send.
        This is the full IPO pipeline:
          INPUT  → get raw text from the input field
          PROCESS → sanitize + dictionary lookup
          OUTPUT → display in chat window
        """
        # If the chatbot was exited, do nothing
        if not self.is_active:
            return

        # ── PHASE 1: INPUT ──
        raw = self.input_field.get().strip()
        if not raw:
            return  # ignore empty messages

        # Clear the input field for next message
        self.input_field.delete(0, tk.END)

        # Show the user's message in chat
        self._display_message("user", raw)

        # ── PHASE 1 continued: SANITIZE ──
        clean = sanitize(raw)

        # ── CHECK FOR EXIT (Kill Command) ──
        if clean in ('exit', 'quit', 'goodbye', 'bye'):
            reply = responses.get(clean, "Goodbye! 👋")
            self._display_message("bot", reply, raw=raw, clean=clean, found=True)
            self._display_message("system", "── loop: TERMINATED  |  break executed ──")

            # Update status badge
            self.status_label.config(text="● loop: TERMINATED", fg="#e05050")

            # Disable input
            self.input_field.config(state=tk.DISABLED)
            self.send_button.config(state=tk.DISABLED, bg="#1a1a1a", fg="#3a3a3a")
            self.is_active = False
            return

        # ── PHASE 2: PROCESS (Dictionary Lookup) ──
        reply = get_response(clean)
        found = clean in responses  # did we find the key?

        # Add a small delay feel (optional — makes it feel more natural)
        # We use root.after() to wait 150ms before showing the bot reply
        self.root.after(
            150,
            lambda: self._display_message("bot", reply, raw=raw, clean=clean, found=found)
        )


    # ── STEP 8: QUICK-SEND HELPER ───────────────────────────
    def _quick_send(self, command):
        """Puts text in the input field and sends it automatically"""
        self.input_field.delete(0, tk.END)
        self.input_field.insert(0, command)
        self.send_message()


    # ── STEP 9: WELCOME MESSAGE ─────────────────────────────
    def _show_welcome(self):
        """Displays intro messages when the app first opens"""
        self._display_message(
            "system",
            "── DecodeLabs AI Chatbot  |  Project 1  |  Batch 2026 ──"
        )
        self._display_message(
            "bot",
            "Hello! I'm DecoBot — a rule-based AI chatbot 🤖"
        )
        self.root.after(500, lambda: self._display_message(
            "bot",
            "I use a Python dictionary (not ML!) to answer your messages. Every reply is 100% traceable.",
            raw="[startup]", clean="[startup]", found=True
        ))
        self.root.after(900, lambda: self._display_message(
            "bot",
            "Type 'help' to see what I know, or click the quick buttons below! 👇"
        ))


# ── STEP 10: ENTRY POINT — RUN THE APP ──────────────────────
# This block runs only when you execute this file directly.
# It does NOT run if this file is imported as a module.
if __name__ == "__main__":

    # Create the main tkinter window (the "root" window)
    root = tk.Tk()

    # Remove the default tkinter icon (optional cosmetic touch)
    root.resizable(True, True)

    # Create our chatbot app, passing the root window into it
    app = ChatbotGUI(root)

    # Start the tkinter event loop — this keeps the window open
    # and listens for user actions (button clicks, key presses, etc.)
    # The program stays here until the window is closed.
    root.mainloop()
