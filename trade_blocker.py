"""
Basic Trading Blocker - Visual Reminder Version
This version shows a checklist window but doesn't block at system level
"""

import tkinter as tk
from tkinter import messagebox
import json
import os
import sys
from datetime import datetime, timedelta
import webbrowser

class BasicTradeBlocker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("⚠️ TRADING CHECKLIST REQUIRED")
        self.root.geometry("600x850")
        self.root.configure(bg='#1a1a1a')

        # Make window stay on top
        self.root.attributes('-topmost', True)
        self.root.grab_set()

        # Configuration
        self.config_file = "checklist_config.json"

        self.checklist_items = self.load_checklist()
        self.checkboxes = []
        self.checkbox_vars = []

        self.create_ui()
        self.center_window()

    def load_checklist(self):
        """Load checklist from config"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                data = json.load(f)
                return data.get('checklist', self.get_default_checklist())
        return self.get_default_checklist()

    def get_default_checklist(self):
        return [
            "Trend direction confirmed on multiple timeframes",
            "Key support/resistance level identified",
            "Volume analysis completed and favorable",
            "Indicator confluence (minimum 3 indicators align)",
            "Risk:Reward ratio is minimum 1:2",
            "Stop loss level determined and valid",
            "Take profit level(s) calculated",
            "Position size calculated based on risk %",
            "No major economic news in next 2 hours",
            "Market volatility is acceptable for strategy",
            "Entry timing aligns with strategy rules",
            "Mental state: Calm, focused, no emotional triggers",
            "Not revenge trading or over-trading today",
            "Trading plan is being followed exactly"
        ]

    def create_ui(self):
        """Create the user interface"""

        # Status indicator
        status_frame = tk.Frame(self.root, bg='#ff8800', height=60)
        status_frame.pack(fill='x')
        status_frame.pack_propagate(False)

        status_label = tk.Label(
            status_frame,
            text="⚠️ VISUAL REMINDER MODE ⚠️",
            font=('Arial', 16, 'bold'),
            bg='#ff8800',
            fg='white'
        )
        status_label.pack(expand=True)

        # Header
        header_frame = tk.Frame(self.root, bg='#1a1a1a')
        header_frame.pack(fill='x', pady=20)

        header_label = tk.Label(
            header_frame,
            text="COMPLETE CHECKLIST BEFORE TRADING",
            font=('Arial', 18, 'bold'),
            bg='#1a1a1a',
            fg='white'
        )
        header_label.pack()

        # Warning
        warning_label = tk.Label(
            self.root,
            text="✋ Complete this checklist BEFORE accessing any trading platform ✋",
            font=('Arial', 11, 'bold'),
            bg='#1a1a1a',
            fg='#ffaa00',
            wraplength=550
        )
        warning_label.pack(pady=(0, 20))

        # Scrollable checklist
        canvas_frame = tk.Frame(self.root, bg='#1a1a1a')
        canvas_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))

        canvas = tk.Canvas(canvas_frame, bg='#2a2a2a', highlightthickness=0)
        scrollbar = tk.Scrollbar(canvas_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#2a2a2a')

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)

        # Create checkboxes
        for i, item in enumerate(self.checklist_items, 1):
            var = tk.BooleanVar()
            self.checkbox_vars.append(var)

            item_frame = tk.Frame(scrollable_frame, bg='#2a2a2a')
            item_frame.pack(fill='x', padx=10, pady=8)

            checkbox = tk.Checkbutton(
                item_frame,
                text=f"{i}. {item}",
                variable=var,
                font=('Arial', 12),
                bg='#2a2a2a',
                fg='white',
                selectcolor='#1a1a1a',
                activebackground='#2a2a2a',
                activeforeground='white',
                wraplength=500,
                justify='left',
                command=self.update_button_state
            )
            checkbox.pack(anchor='w')
            self.checkboxes.append(checkbox)

        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        # Progress
        self.progress_frame = tk.Frame(self.root, bg='#1a1a1a')
        self.progress_frame.pack(fill='x', padx=20, pady=(0, 10))

        self.progress_label = tk.Label(
            self.progress_frame,
            text="Progress: 0/" + str(len(self.checklist_items)),
            font=('Arial', 12, 'bold'),
            bg='#1a1a1a',
            fg='white'
        )
        self.progress_label.pack()

        # Buttons
        button_frame = tk.Frame(self.root, bg='#1a1a1a')
        button_frame.pack(fill='x', padx=20, pady=(0, 20))

        self.unlock_button = tk.Button(
            button_frame,
            text="✅ CONTINUE TO TRADING",
            font=('Arial', 14, 'bold'),
            bg='#444444',
            fg='#888888',
            state='disabled',
            height=2,
            command=self.unlock_and_open,
            cursor='arrow'
        )
        self.unlock_button.pack(fill='x', pady=(0, 10))

        reset_button = tk.Button(
            button_frame,
            text="🔄 Reset Checklist",
            font=('Arial', 11),
            bg='#555555',
            fg='white',
            command=self.reset_checklist
        )
        reset_button.pack(fill='x')

    def update_button_state(self):
        """Update button state based on checkboxes"""
        checked_count = sum(var.get() for var in self.checkbox_vars)
        total_count = len(self.checkbox_vars)

        self.progress_label.config(
            text=f"Progress: {checked_count}/{total_count}",
            fg='#00ff00' if checked_count == total_count else 'white'
        )

        if checked_count == total_count:
            self.unlock_button.config(
                state='normal',
                bg='#00aa00',
                fg='white',
                cursor='hand2'
            )
        else:
            self.unlock_button.config(
                state='disabled',
                bg='#444444',
                fg='#888888',
                cursor='arrow'
            )

    def unlock_and_open(self):
        """Open trading platform"""
        # Load config for URL
        trading_url = "https://www.tradingview.com/chart/"
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                data = json.load(f)
                trading_url = data.get('trading_url', trading_url)

        messagebox.showinfo(
            "Checklist Complete",
            "✓ All criteria checked!\n\n"
            "Opening trading platform...\n\n"
            "Remember: Trade with discipline. Follow your plan."
        )

        # Open trading platform
        webbrowser.open(trading_url)

        # Save unlock time (for potential future features)
        unlock_time = datetime.now() + timedelta(hours=4)
        with open('unlock_time.json', 'w') as f:
            json.dump({'unlock_time': unlock_time.isoformat()}, f)

        # Close app
        self.root.destroy()

    def reset_checklist(self):
        """Reset all checkboxes"""
        for var in self.checkbox_vars:
            var.set(False)
        self.update_button_state()

    def center_window(self):
        """Center window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def run(self):
        """Start the application"""
        self.root.mainloop()


if __name__ == "__main__":
    app = BasicTradeBlocker()
    app.run()