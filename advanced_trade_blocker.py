"""
Advanced Trading Blocker with Hosts File Integration
This version actually BLOCKS TradingView at the system level until checklist is complete
"""

import tkinter as tk
from tkinter import messagebox
import json
import os
import sys
from datetime import datetime, timedelta
import webbrowser
import ctypes

class AdvancedTradeBlocker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("⚠️ TRADING BLOCKED - COMPLETE CHECKLIST")
        self.root.geometry("600x850")
        self.root.configure(bg='#1a1a1a')
        
        # Make window stay on top
        self.root.attributes('-topmost', True)
        self.root.grab_set()
        
        # Check if running as admin (needed for hosts file)
        self.is_admin = self.check_admin()
        
        # Configuration
        self.config_file = "checklist_config.json"
        self.hosts_file = r"C:\Windows\System32\drivers\etc\hosts"
        self.blocked_domains = [
            "www.tradingview.com",
            "tradingview.com",
            "uk.tradingview.com",
            "in.tradingview.com",
            "br.tradingview.com"
        ]
        
        self.checklist_items = self.load_checklist()
        self.checkboxes = []
        self.checkbox_vars = []
        
        self.create_ui()
        self.center_window()
        
        # Block TradingView on startup
        if self.is_admin:
            self.block_tradingview()
    
    def check_admin(self):
        """Check if running with administrator privileges"""
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
    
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
    
    def block_tradingview(self):
        """Add TradingView to hosts file to block it"""
        try:
            with open(self.hosts_file, 'r') as f:
                hosts_content = f.read()
            
            # Check if already blocked
            if "tradingview.com" in hosts_content:
                return
            
            # Add blocking entries
            with open(self.hosts_file, 'a') as f:
                f.write("\n\n# Trading Blocker - Auto-added\n")
                for domain in self.blocked_domains:
                    f.write(f"127.0.0.1 {domain}\n")
            
            # Flush DNS cache
            os.system("ipconfig /flushdns > nul 2>&1")
            
            return True
        except PermissionError:
            messagebox.showwarning(
                "Administrator Required",
                "⚠️ This app needs administrator privileges to block TradingView.\n\n"
                "Right-click the script and select 'Run as administrator'\n\n"
                "Without admin rights, blocking won't work (visual reminder only)."
            )
            return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to block TradingView: {e}")
            return False
    
    def unblock_tradingview(self):
        """Remove TradingView from hosts file"""
        try:
            with open(self.hosts_file, 'r') as f:
                lines = f.readlines()
            
            # Remove blocking entries
            with open(self.hosts_file, 'w') as f:
                skip_next = False
                for line in lines:
                    # Skip the blocker comment and related entries
                    if "Trading Blocker" in line:
                        skip_next = True
                        continue
                    if skip_next and "tradingview.com" in line:
                        continue
                    else:
                        skip_next = False
                        f.write(line)
            
            # Flush DNS cache
            os.system("ipconfig /flushdns > nul 2>&1")
            
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Failed to unblock TradingView: {e}")
            return False
    
    def create_ui(self):
        """Create the user interface"""
        
        # Status indicator
        status_frame = tk.Frame(self.root, bg='#ff0000', height=60)
        status_frame.pack(fill='x')
        status_frame.pack_propagate(False)
        
        if self.is_admin:
            status_text = "🔒 TRADINGVIEW IS BLOCKED 🔒"
            status_color = '#ff0000'
        else:
            status_text = "⚠️ NOT RUNNING AS ADMIN - LIMITED BLOCKING ⚠️"
            status_color = '#ff8800'
            status_frame.config(bg=status_color)
        
        status_label = tk.Label(
            status_frame,
            text=status_text,
            font=('Arial', 16, 'bold'),
            bg=status_color,
            fg='white'
        )
        status_label.pack(expand=True)
        
        # Header
        header_frame = tk.Frame(self.root, bg='#1a1a1a')
        header_frame.pack(fill='x', pady=20)
        
        header_label = tk.Label(
            header_frame,
            text="COMPLETE CHECKLIST TO UNLOCK TRADING",
            font=('Arial', 18, 'bold'),
            bg='#1a1a1a',
            fg='white'
        )
        header_label.pack()
        
        # Warning
        warning_label = tk.Label(
            self.root,
            text="✋ TradingView will remain blocked until ALL items are checked ✋",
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
            text="🔓 UNLOCK TRADING PLATFORM",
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
        """Unlock trading and open platform"""
        if self.is_admin:
            # Unblock TradingView
            if self.unblock_tradingview():
                messagebox.showinfo(
                    "Unlocked!",
                    "✓ All criteria checked!\n\n"
                    "TradingView is now unblocked.\n"
                    "Opening trading platform...\n\n"
                    "Trade with discipline. Follow your plan."
                )
            else:
                messagebox.showerror(
                    "Error",
                    "Failed to unblock TradingView. Check permissions."
                )
                return
        else:
            messagebox.showinfo(
                "Checklist Complete",
                "✓ All criteria checked!\n\n"
                "Opening trading platform...\n\n"
                "(Note: Run as administrator for automatic blocking)"
            )
        
        # Open TradingView
        webbrowser.open("https://www.tradingview.com/chart/")
        
        # Save unlock time (for auto re-lock)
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
        
        # On close, re-block TradingView if not unlocked
        if self.is_admin and sum(var.get() for var in self.checkbox_vars) < len(self.checkbox_vars):
            self.block_tradingview()


if __name__ == "__main__":
    # Check if we need to re-run with admin privileges
    if not ctypes.windll.shell32.IsUserAnAdmin():
        messagebox.showinfo(
            "Administrator Access Recommended",
            "⚠️ For FULL BLOCKING functionality:\n\n"
            "1. Close this window\n"
            "2. Right-click this script\n"
            "3. Select 'Run as administrator'\n\n"
            "Click OK to continue with limited functionality..."
        )
    
    app = AdvancedTradeBlocker()
    app.run()
