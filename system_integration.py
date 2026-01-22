"""
System Integration Setup for Trading Blocker
Sets up auto-start on Windows boot and desktop shortcuts
"""

import os
import sys
import tkinter as tk
from tkinter import messagebox, filedialog
import subprocess
import shutil

class SystemIntegration:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Trading Blocker - System Integration Setup")
        self.root.geometry("500x600")
        self.root.configure(bg='#1a1a1a')

        # Get current directory
        self.current_dir = os.path.dirname(os.path.abspath(__file__))
        self.advanced_blocker = os.path.join(self.current_dir, "advanced_trade_blocker.py")
        self.basic_blocker = os.path.join(self.current_dir, "trade_blocker.py")

        self.create_ui()
        self.center_window()

    def create_ui(self):
        """Create the user interface"""
        # Header
        header_frame = tk.Frame(self.root, bg='#1a1a1a')
        header_frame.pack(fill='x', pady=20)

        header_label = tk.Label(
            header_frame,
            text="SYSTEM INTEGRATION SETUP",
            font=('Arial', 16, 'bold'),
            bg='#1a1a1a',
            fg='white'
        )
        header_label.pack()

        subtitle_label = tk.Label(
            header_frame,
            text="Configure auto-start and shortcuts",
            font=('Arial', 10),
            bg='#1a1a1a',
            fg='#888888'
        )
        subtitle_label.pack(pady=(5, 0))

        # Options frame
        options_frame = tk.Frame(self.root, bg='#2a2a2a', padx=20, pady=20)
        options_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))

        # Option buttons
        button_style = {
            'font': ('Arial', 11),
            'bg': '#444444',
            'fg': 'white',
            'activebackground': '#555555',
            'activeforeground': 'white',
            'height': 2,
            'width': 40
        }

        tk.Button(
            options_frame,
            text="1. Add to Windows Startup",
            command=self.add_to_startup,
            **button_style
        ).pack(pady=(0, 10))

        tk.Button(
            options_frame,
            text="2. Create Desktop Shortcut (Advanced)",
            command=self.create_desktop_shortcut_advanced,
            **button_style
        ).pack(pady=(0, 10))

        tk.Button(
            options_frame,
            text="3. Create Desktop Shortcut (Basic)",
            command=self.create_desktop_shortcut_basic,
            **button_style
        ).pack(pady=(0, 10))

        tk.Button(
            options_frame,
            text="4. Remove from Startup",
            command=self.remove_from_startup,
            **button_style
        ).pack(pady=(0, 10))

        tk.Button(
            options_frame,
            text="5. Test Auto-Start Setup",
            command=self.test_startup,
            **button_style
        ).pack(pady=(0, 10))

        tk.Button(
            options_frame,
            text="6. Full Setup (Recommended)",
            command=self.full_setup,
            bg='#00aa00',
            fg='white',
            **{k: v for k, v in button_style.items() if k not in ['bg', 'fg']}
        ).pack(pady=(10, 0))

        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Select an option above",
            font=('Arial', 10),
            bg='#1a1a1a',
            fg='#888888',
            wraplength=450
        )
        self.status_label.pack(pady=(0, 20))

        # Close button
        close_button = tk.Button(
            self.root,
            text="Close",
            font=('Arial', 11),
            bg='#666666',
            fg='white',
            command=self.root.destroy
        )
        close_button.pack(pady=(0, 20))

    def add_to_startup(self):
        """Add blocker to Windows startup"""
        try:
            # Get startup folder
            startup_folder = os.path.join(
                os.environ['APPDATA'],
                'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup'
            )

            # Create VBS script for silent startup
            vbs_content = f'''Set WshShell = CreateObject("WScript.Shell")
WshShell.Run chr(34) & "{self.advanced_blocker}" & chr(34), 0
Set WshShell = Nothing'''

            vbs_path = os.path.join(startup_folder, "TradingBlocker.vbs")

            with open(vbs_path, 'w') as f:
                f.write(vbs_content)

            self.status_label.config(
                text="✓ Added to Windows startup!\nBlocker will run automatically when Windows starts.",
                fg='#00ff00'
            )

        except Exception as e:
            self.status_label.config(
                text=f"✗ Failed to add to startup: {e}",
                fg='#ff0000'
            )

    def remove_from_startup(self):
        """Remove blocker from Windows startup"""
        try:
            startup_folder = os.path.join(
                os.environ['APPDATA'],
                'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup'
            )

            vbs_path = os.path.join(startup_folder, "TradingBlocker.vbs")

            if os.path.exists(vbs_path):
                os.remove(vbs_path)
                self.status_label.config(
                    text="✓ Removed from Windows startup.",
                    fg='#00ff00'
                )
            else:
                self.status_label.config(
                    text="⚠️ Not found in startup folder.",
                    fg='#ffaa00'
                )

        except Exception as e:
            self.status_label.config(
                text=f"✗ Failed to remove from startup: {e}",
                fg='#ff0000'
            )

    def create_desktop_shortcut_advanced(self):
        """Create desktop shortcut for advanced blocker"""
        try:
            desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
            shortcut_path = os.path.join(desktop, "Trading Blocker (Advanced).lnk")

            # Create VBS script for the shortcut target
            vbs_target = os.path.join(self.current_dir, "run_blocker.vbs")
            vbs_content = f'''Set WshShell = CreateObject("WScript.Shell")
WshShell.Run chr(34) & "{self.advanced_blocker}" & chr(34), 0
Set WshShell = Nothing'''

            with open(vbs_target, 'w') as f:
                f.write(vbs_content)

            # Create shortcut using PowerShell
            ps_command = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "wscript.exe"
$Shortcut.Arguments = '"{vbs_target}"'
$Shortcut.WorkingDirectory = "{self.current_dir}"
$Shortcut.IconLocation = "python.exe,0"
$Shortcut.Description = "Trading Blocker - Advanced Mode"
$Shortcut.Save()
'''

            subprocess.run(["powershell", "-Command", ps_command], capture_output=True)

            self.status_label.config(
                text="✓ Desktop shortcut created!\nDouble-click to run advanced blocker.",
                fg='#00ff00'
            )

        except Exception as e:
            self.status_label.config(
                text=f"✗ Failed to create shortcut: {e}",
                fg='#ff0000'
            )

    def create_desktop_shortcut_basic(self):
        """Create desktop shortcut for basic blocker"""
        try:
            desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
            shortcut_path = os.path.join(desktop, "Trading Blocker (Basic).lnk")

            # Create shortcut using PowerShell
            ps_command = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "python.exe"
$Shortcut.Arguments = '"{self.basic_blocker}"'
$Shortcut.WorkingDirectory = "{self.current_dir}"
$Shortcut.IconLocation = "python.exe,0"
$Shortcut.Description = "Trading Blocker - Basic Mode"
$Shortcut.Save()
'''

            subprocess.run(["powershell", "-Command", ps_command], capture_output=True)

            self.status_label.config(
                text="✓ Desktop shortcut created!\nDouble-click to run basic blocker.",
                fg='#00ff00'
            )

        except Exception as e:
            self.status_label.config(
                text=f"✗ Failed to create shortcut: {e}",
                fg='#ff0000'
            )

    def test_startup(self):
        """Test if startup setup works"""
        startup_folder = os.path.join(
            os.environ['APPDATA'],
            'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup'
        )

        vbs_path = os.path.join(startup_folder, "TradingBlocker.vbs")

        if os.path.exists(vbs_path):
            self.status_label.config(
                text="✓ Startup script found!\nWill run on next Windows restart.",
                fg='#00ff00'
            )
        else:
            self.status_label.config(
                text="✗ Startup script not found.\nRun option 1 to add to startup.",
                fg='#ff0000'
            )

    def full_setup(self):
        """Complete setup: startup + shortcuts"""
        try:
            self.add_to_startup()
            self.create_desktop_shortcut_advanced()
            self.create_desktop_shortcut_basic()

            self.status_label.config(
                text="✓ FULL SETUP COMPLETE!\n\n"
                     "• Added to Windows startup\n"
                     "• Created desktop shortcuts\n\n"
                     "Restart computer to test auto-start.",
                fg='#00ff00'
            )

        except Exception as e:
            self.status_label.config(
                text=f"✗ Setup failed: {e}",
                fg='#ff0000'
            )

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
    app = SystemIntegration()
    app.run()