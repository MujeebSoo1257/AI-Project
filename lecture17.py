import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

# ------------------- FIGHTING GAME (FREEFIRE STYLE) -------------------
class FightingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🔥 1v1 FIGHTING ARENA - FreeFire Style 🔥")
        self.root.geometry("1200x700")
        self.root.configure(bg='#1a1a2e')
        
        # Game Variables
        self.player_health = 100
        self.enemy_health = 100
        self.player_energy = 100
        self.enemy_energy = 100
        self.round = 1
        self.game_active = False
        self.player_combo = 0
        self.enemy_combo = 0
        
        # Colors
        self.player_color = "#3498db"
        self.enemy_color = "#e74c3c"
        
        # Center window
        self.center_window()
        
        # Create UI
        self.create_widgets()
        
    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - 1200) // 2
        y = (self.root.winfo_screenheight() - 700) // 2
        self.root.geometry(f'1200x700+{x}+{y}')
    
    def create_widgets(self):
        # Title Frame
        title_frame = tk.Frame(self.root, bg='#16213e', height=80)
        title_frame.pack(fill=tk.X)
        
        title = tk.Label(title_frame, text="⚔️ 1v1 FIGHTING ARENA ⚔️", 
                        font=("Arial", 28, "bold"), bg='#16213e', fg='#e94560')
        title.pack(pady=15)
        
        # VS Frame
        vs_frame = tk.Frame(self.root, bg='#1a1a2e', height=200)
        vs_frame.pack(fill=tk.X, pady=20)
        
        # Player Side
        player_frame = tk.Frame(vs_frame, bg='#1a1a2e')
        player_frame.pack(side=tk.LEFT, expand=True, padx=50)
        
        self.player_avatar = tk.Label(player_frame, text="👤 PLAYER", 
                                     font=("Arial", 24, "bold"), bg='#1a1a2e', fg='#3498db')
        self.player_avatar.pack()
        
        # Player Health Bar
        tk.Label(player_frame, text="HEALTH", font=("Arial", 12), bg='#1a1a2e', fg='white').pack()
        self.player_health_canvas = tk.Canvas(player_frame, width=300, height=25, bg='#333', highlightthickness=0)
        self.player_health_canvas.pack()
        self.player_health_bar = self.player_health_canvas.create_rectangle(0, 0, 300, 25, fill='#2ecc71')
        self.player_health_text = tk.Label(player_frame, text="100%", font=("Arial", 12), bg='#1a1a2e', fg='#2ecc71')
        self.player_health_text.pack()
        
        # Player Energy Bar
        tk.Label(player_frame, text="ENERGY", font=("Arial", 12), bg='#1a1a2e', fg='white').pack()
        self.player_energy_canvas = tk.Canvas(player_frame, width=300, height=15, bg='#333', highlightthickness=0)
        self.player_energy_canvas.pack()
        self.player_energy_bar = self.player_energy_canvas.create_rectangle(0, 0, 300, 15, fill='#f1c40f')
        
        # VS Text
        vs_label = tk.Label(vs_frame, text="VS", font=("Arial", 40, "bold"), bg='#1a1a2e', fg='#e94560')
        vs_label.pack(side=tk.LEFT, expand=True)
        
        # Enemy Side
        enemy_frame = tk.Frame(vs_frame, bg='#1a1a2e')
        enemy_frame.pack(side=tk.RIGHT, expand=True, padx=50)
        
        self.enemy_avatar = tk.Label(enemy_frame, text="👾 ENEMY", 
                                    font=("Arial", 24, "bold"), bg='#1a1a2e', fg='#e74c3c')
        self.enemy_avatar.pack()
        
        # Enemy Health Bar
        tk.Label(enemy_frame, text="HEALTH", font=("Arial", 12), bg='#1a1a2e', fg='white').pack()
        self.enemy_health_canvas = tk.Canvas(enemy_frame, width=300, height=25, bg='#333', highlightthickness=0)
        self.enemy_health_canvas.pack()
        self.enemy_health_bar = self.enemy_health_canvas.create_rectangle(0, 0, 300, 25, fill='#e74c3c')
        self.enemy_health_text = tk.Label(enemy_frame, text="100%", font=("Arial", 12), bg='#1a1a2e', fg='#e74c3c')
        self.enemy_health_text.pack()
        
        # Enemy Energy Bar
        tk.Label(enemy_frame, text="ENERGY", font=("Arial", 12), bg='#1a1a2e', fg='white').pack()
        self.enemy_energy_canvas = tk.Canvas(enemy_frame, width=300, height=15, bg='#333', highlightthickness=0)
        self.enemy_energy_canvas.pack()
        self.enemy_energy_bar = self.enemy_energy_canvas.create_rectangle(0, 0, 300, 15, fill='#f1c40f')
        
        # Combat Log
        log_frame = tk.Frame(self.root, bg='#0f3460')
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tk.Label(log_frame, text="⚔️ COMBAT LOG ⚔️", font=("Arial", 14, "bold"), 
                bg='#0f3460', fg='#e94560').pack()
        
        self.log_text = tk.Text(log_frame, height=8, bg='#1a1a2e', fg='#ecf0f1', 
                               font=("Courier", 10), wrap=tk.WORD)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Scrollbar for log
        scrollbar = tk.Scrollbar(self.log_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.log_text.yview)
        
        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg='#1a1a2e')
        btn_frame.pack(pady=20)
        
        # Attack Buttons
        self.punch_btn = tk.Button(btn_frame, text="👊 PUNCH", command=self.player_punch,
                                  bg='#e74c3c', fg='white', font=("Arial", 12, "bold"),
                                  width=12, height=2, cursor='hand2', state='disabled')
        self.punch_btn.pack(side=tk.LEFT, padx=10)
        
        self.kick_btn = tk.Button(btn_frame, text="🦶 KICK", command=self.player_kick,
                                 bg='#e67e22', fg='white', font=("Arial", 12, "bold"),
                                 width=12, height=2, cursor='hand2', state='disabled')
        self.kick_btn.pack(side=tk.LEFT, padx=10)
        
        self.special_btn = tk.Button(btn_frame, text="💥 SPECIAL", command=self.player_special,
                                    bg='#9b59b6', fg='white', font=("Arial", 12, "bold"),
                                    width=12, height=2, cursor='hand2', state='disabled')
        self.special_btn.pack(side=tk.LEFT, padx=10)
        
        self.heal_btn = tk.Button(btn_frame, text="💊 HEAL", command=self.player_heal,
                                 bg='#2ecc71', fg='white', font=("Arial", 12, "bold"),
                                 width=12, height=2, cursor='hand2', state='disabled')
        self.heal_btn.pack(side=tk.LEFT, padx=10)
        
        # Start Button
        self.start_btn = tk.Button(self.root, text="🔥 START FIGHT 🔥", command=self.start_game,
                                  bg='#e94560', fg='white', font=("Arial", 16, "bold"),
                                  padx=40, pady=10, cursor='hand2')
        self.start_btn.pack(pady=10)
        
        # Round Label
        self.round_label = tk.Label(self.root, text="ROUND 1", font=("Arial", 14, "bold"),
                                   bg='#1a1a2e', fg='#f1c40f')
        self.round_label.pack()
    
    def add_log(self, message):
        """Add message to combat log"""
        self.log_text.insert(tk.END, f">>> {message}\n")
        self.log_text.see(tk.END)
    
    def update_health_bars(self):
        """Update health bars display"""
        # Player health
        player_width = (self.player_health / 100) * 300
        self.player_health_canvas.coords(self.player_health_bar, 0, 0, player_width, 25)
        
        # Change color based on health
        if self.player_health > 60:
            self.player_health_canvas.itemconfig(self.player_health_bar, fill='#2ecc71')
        elif self.player_health > 30:
            self.player_health_canvas.itemconfig(self.player_health_bar, fill='#f1c40f')
        else:
            self.player_health_canvas.itemconfig(self.player_health_bar, fill='#e74c3c')
        
        self.player_health_text.config(text=f"{int(self.player_health)}%")
        
        # Enemy health
        enemy_width = (self.enemy_health / 100) * 300
        self.enemy_health_canvas.coords(self.enemy_health_bar, 0, 0, enemy_width, 25)
        
        if self.enemy_health > 60:
            self.enemy_health_canvas.itemconfig(self.enemy_health_bar, fill='#e74c3c')
        elif self.enemy_health > 30:
            self.enemy_health_canvas.itemconfig(self.enemy_health_bar, fill='#f1c40f')
        else:
            self.enemy_health_canvas.itemconfig(self.enemy_health_bar, fill='#95a5a6')
        
        self.enemy_health_text.config(text=f"{int(self.enemy_health)}%")
        
        # Energy bars
        player_energy_width = (self.player_energy / 100) * 300
        self.player_energy_canvas.coords(self.player_energy_bar, 0, 0, player_energy_width, 15)
        
        enemy_energy_width = (self.enemy_energy / 100) * 300
        self.enemy_energy_canvas.coords(self.enemy_energy_bar, 0, 0, enemy_energy_width, 15)
    
    def player_punch(self):
        """Player performs punch attack"""
        if not self.game_active:
            return
        
        damage = random.randint(10, 20)
        self.enemy_health -= damage
        self.player_energy -= 10
        
        self.add_log(f"👊 YOU PUNCHED ENEMY for {damage} damage!")
        
        # Create punch effect
        self.create_effect(self.enemy_avatar, "POW!")
        
        self.update_health_bars()
        self.check_winner()
        
        if self.game_active:
            self.root.after(500, self.enemy_turn)
    
    def player_kick(self):
        """Player performs kick attack"""
        if not self.game_active:
            return
        
        damage = random.randint(15, 25)
        self.enemy_health -= damage
        self.player_energy -= 15
        
        self.add_log(f"🦶 YOU KICKED ENEMY for {damage} damage!")
        
        # Create kick effect
        self.create_effect(self.enemy_avatar, "KICK!")
        
        self.update_health_bars()
        self.check_winner()
        
        if self.game_active:
            self.root.after(500, self.enemy_turn)
    
    def player_special(self):
        """Player performs special attack"""
        if not self.game_active:
            return
        
        if self.player_energy >= 50:
            damage = random.randint(30, 50)
            self.enemy_health -= damage
            self.player_energy -= 50
            
            self.add_log(f"💥 SPECIAL ATTACK! You dealt {damage} MASSIVE damage!")
            
            # Create special effect
            self.create_effect(self.enemy_avatar, "SPECIAL!")
            self.create_flash()
            
            self.update_health_bars()
            self.check_winner()
            
            if self.game_active:
                self.root.after(500, self.enemy_turn)
        else:
            self.add_log("❌ Not enough energy for special attack!")
    
    def player_heal(self):
        """Player heals"""
        if not self.game_active:
            return
        
        if self.player_energy >= 30:
            heal = random.randint(15, 25)
            self.player_health = min(100, self.player_health + heal)
            self.player_energy -= 30
            
            self.add_log(f"💊 You healed for {heal} HP!")
            self.create_effect(self.player_avatar, "HEAL!")
            
            self.update_health_bars()
            self.check_winner()
            
            if self.game_active:
                self.root.after(500, self.enemy_turn)
        else:
            self.add_log("❌ Not enough energy to heal!")
    
    def enemy_turn(self):
        """Enemy AI turn"""
        if not self.game_active:
            return
        
        self.add_log("🤖 ENEMY is attacking...")
        
        # Enemy AI decision
        move = random.choice(['punch', 'kick', 'special', 'heal'])
        
        if move == 'punch' and self.enemy_energy >= 10:
            damage = random.randint(10, 20)
            self.player_health -= damage
            self.enemy_energy -= 10
            self.add_log(f"👊 ENEMY PUNCHED you for {damage} damage!")
            self.create_effect(self.player_avatar, "OOF!")
            
        elif move == 'kick' and self.enemy_energy >= 15:
            damage = random.randint(15, 25)
            self.player_health -= damage
            self.enemy_energy -= 15
            self.add_log(f"🦶 ENEMY KICKED you for {damage} damage!")
            self.create_effect(self.player_avatar, "KICK!")
            
        elif move == 'special' and self.enemy_energy >= 50:
            damage = random.randint(30, 50)
            self.player_health -= damage
            self.enemy_energy -= 50
            self.add_log(f"💥 ENEMY SPECIAL ATTACK! {damage} damage!")
            self.create_effect(self.player_avatar, "SPECIAL!")
            self.create_flash()
            
        elif move == 'heal' and self.enemy_energy >= 30:
            heal = random.randint(15, 25)
            self.enemy_health = min(100, self.enemy_health + heal)
            self.enemy_energy -= 30
            self.add_log(f"💊 ENEMY healed for {heal} HP!")
            self.create_effect(self.enemy_avatar, "HEAL!")
        
        else:
            # Default attack
            damage = random.randint(5, 15)
            self.player_health -= damage
            self.enemy_energy -= 5
            self.add_log(f"👊 ENEMY attacked for {damage} damage!")
        
        # Regen energy
        self.player_energy = min(100, self.player_energy + 5)
        self.enemy_energy = min(100, self.enemy_energy + 5)
        
        self.update_health_bars()
        self.check_winner()
    
    def create_effect(self, target, text):
        """Create visual effect on target"""
        effect = tk.Label(target, text=text, font=("Arial", 18, "bold"),
                         bg='#1a1a2e', fg='#e94560')
        effect.place(relx=0.5, rely=0.5, anchor='center')
        self.root.after(500, effect.destroy)
    
    def create_flash(self):
        """Create screen flash effect"""
        flash = tk.Frame(self.root, bg='white')
        flash.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.root.after(100, flash.destroy)
    
    def check_winner(self):
        """Check if someone won"""
        if self.player_health <= 0:
            self.game_active = False
            self.add_log("💀 GAME OVER! YOU LOST! 💀")
            messagebox.showinfo("Game Over", f"💀 YOU LOST! 💀\n\nEnemy defeated you!\n\nFinal Score: {self.score if hasattr(self, 'score') else 0}")
            self.enable_buttons(False)
            self.start_btn.config(state='normal', text="🔥 PLAY AGAIN 🔥")
            
        elif self.enemy_health <= 0:
            self.game_active = False
            self.add_log("🏆 VICTORY! YOU WON! 🏆")
            messagebox.showinfo("Victory", "🏆 YOU WON THE FIGHT! 🏆\n\nCongratulations Champion!")
            self.enable_buttons(False)
            self.start_btn.config(state='normal', text="🔥 PLAY AGAIN 🔥")
    
    def enable_buttons(self, enabled):
        """Enable/disable attack buttons"""
        state = 'normal' if enabled else 'disabled'
        self.punch_btn.config(state=state)
        self.kick_btn.config(state=state)
        self.special_btn.config(state=state)
        self.heal_btn.config(state=state)
    
    def start_game(self):
        """Start new game"""
        self.game_active = True
        self.player_health = 100
        self.enemy_health = 100
        self.player_energy = 100
        self.enemy_energy = 100
        self.round += 1
        
        # Clear log
        self.log_text.delete(1.0, tk.END)
        
        self.add_log("⚔️ FIGHT STARTED! ⚔️")
        self.add_log("🔥 Use attacks to defeat the enemy!")
        self.add_log("💪 Special attacks need 50 energy!")
        self.add_log("💊 Healing needs 30 energy!")
        
        self.update_health_bars()
        self.enable_buttons(True)
        self.start_btn.config(state='disabled', text="⚔️ FIGHT IN PROGRESS ⚔️")
        self.round_label.config(text=f"ROUND {self.round}")
        
        # Random start
        if random.choice([True, False]):
            self.add_log("🎲 YOU START FIRST!")
        else:
            self.add_log("🎲 ENEMY STARTS FIRST!")
            self.root.after(1000, self.enemy_turn)

# ------------------- RUN GAME -------------------
if __name__ == "__main__":
    root = tk.Tk()
    game = FightingGame(root)
    root.mainloop()
