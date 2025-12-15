# ========================================================================================
# PROYEK UAS PEMROGRAMAN BERORIENTASI OBJEK (PBO)
# Judul Aplikasi : Math Orb Shooter
# Deskripsi      : Game shooter edukasi matematika dengan penerapan konsep OOP lengkap.
# ========================================================================================

import pygame, sys, random, math, json, os
from typing import List, Optional

# -------- PATH MANAGEMENT ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSET_DIR = os.path.join(BASE_DIR, "assets")
DATA_DIR  = os.path.join(BASE_DIR, "data")

# -------- CONFIG (KONFIGURASI) ----------
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Pengaturan Wave (Durasi per wave)
WAVE_DURATION = 45 # Setiap 45 detik ganti wave
TOTAL_GAME_TIME = WAVE_DURATION * 3 

MAX_MONSTERS = 5
BG_IMAGE = os.path.join(ASSET_DIR, "forest.png")
HEART_FULL_IMG = os.path.join(ASSET_DIR, "heart_full.png")
HEART_EMPTY_IMG = os.path.join(ASSET_DIR, "heart_empty.png")
SHOOT_SOUND = os.path.join(ASSET_DIR, "shoot.wav")
HURT_SOUND = os.path.join(ASSET_DIR, "hurt.wav")
GAMEOVER_SOUND = os.path.join(ASSET_DIR, "gameover.wav")
PLAYER_IMG = os.path.join(ASSET_DIR, "player.png")

# Warna-warna (Konstanta)
WHITE = (255,255,255)
BLACK = (0,0,0)
INPUT_BG = (10,10,10,200)
RED = (255,50,50)
ORANGE = (255,170,50)
GRAY = (100, 100, 100)
YELLOW = (255, 255, 0)

# Fungsi bantuan matematika
def dist(a,b):
    """Menghitung jarak Euclidean antara dua titik."""
    return math.hypot(a[0]-b[0], a[1]-b[1])

def clamp(n, a, b):
    """Membatasi nilai n agar tetap berada di antara a dan b."""
    return max(a, min(b, n))

# ========================================================================================
# 1. CLASS CHARACTER (BASE CLASS): Inheritance Base & Encapsulation [OOP Concept]
# ========================================================================================
class Character:
    """
    Kelas Induk (Parent Class) untuk semua objek hidup dalam game (Player & Monster).
    Menerapkan Encapsulation pada atribut posisi.
    """
    def __init__(self, x:int, y:int):
        # Encapsulation: Penggunaan underscore (_) menandakan atribut ini protected.
        self._x = x  
        self._y = y

    @property
    def pos(self):
        """Getter untuk mendapatkan posisi karakter."""
        return (self._x, self._y)

# ========================================================================================
# 2. CLASS PLAYER: Inheritance (Mewarisi Character) [OOP Concept]
# ========================================================================================
class Player(Character):
    """
    Kelas Player yang mewarisi sifat dari kelas Character.
    Mengelola logika gerakan, nyawa, dan tampilan pemain.
    """
    def __init__(self, x:int, y:int):
        # Inheritance: Memanggil konstruktor kelas induk (Character)
        super().__init__(x,y)
        self._speed = 200
        self._radius = 18
        self.max_hp = 3
        self.hp = 3
        self.invincible = 0 
        
        # --- LOGIKA GAMBAR & ANIMASI ---
        self.img_right = None 
        self.img_left = None  
        self.facing_right = True 

        # Menggunakan aset gambar player
        if os.path.exists(PLAYER_IMG):
            try:
                img = pygame.image.load(PLAYER_IMG).convert_alpha()
                img = pygame.transform.smoothscale(img, (100, 100))
                self.img_right = img 
                self.img_left = pygame.transform.flip(img, True, False) 
            except Exception:
                self.img_right = None
                self.img_left = None

    def move(self, dx, dt):
        """Mengubah posisi horizontal pemain (Encapsulation: memodifikasi _x internal)."""
        self._x += dx * self._speed * dt
        self._x = clamp(self._x, 30, SCREEN_WIDTH - 230)

        # Logika animasi flip (hadap kanan/kiri)
        if dx > 0:
            self.facing_right = True
        elif dx < 0:
            self.facing_right = False

    def update(self, dt):
        """Mengupdate status player (misal: durasi kebal/invincible)."""
        if self.invincible > 0:
            self.invincible -= dt

    def draw(self, surf):
        """Menggambar player ke layar."""
        if self.img_right and self.img_left:
            # Efek kedip jika kena hit
            if self.invincible > 0:
                if int(self.invincible * 10) % 2 == 0:
                    return 
            
            current_img = self.img_right if self.facing_right else self.img_left
            rect = current_img.get_rect(center=(int(self._x), int(self._y)))
            surf.blit(current_img, rect)
            
        else:
            # Fallback jika gambar tidak ditemukan
            color = (30,120,240) if self.invincible <= 0 else (200, 200, 255)
            pygame.draw.rect(surf, color, (self._x-16, self._y-16, 32, 32))
            pygame.draw.circle(surf, (120,200,255), (int(self._x), int(self._y)), 5)

# ========================================================================================
# 3. CLASS MONSTER SYSTEM: Polymorphism Base [OOP Concept]
# ========================================================================================
class Monster(Character):
    """
    Kelas dasar untuk musuh. Mewarisi Character.
    Menyediakan kerangka metode 'generate_question' untuk di-Override oleh kelas anak.
    """
    def __init__(self, x:int, y:int, speed:float):
        super().__init__(x,y)
        self._speed = speed
        self._radius = 18
        self._question = ""
        self._answer = 0
        self._alive = True
        self._blink = 0.0
        
        # [OOP] Polymorphism: Metode ini akan berperilaku beda tergantung kelas turunannya (AddMonster, SubMonster, dll)
        self.generate_question() 

    def generate_question(self):
        """
        Metode virtual/default.
        [OOP] Method Overriding: Metode ini AKAN diganti isinya oleh kelas turunan.
        """
        self._question = "0 + 0 = ?"
        self._answer = 0

    # Getter methods (Encapsulation)
    def get_question(self):
        return self._question

    def get_answer(self):
        return self._answer

    def is_alive(self):
        return self._alive

    def hit(self):
        self._alive = False

    def update(self, dt, player_pos):
        """Logika pergerakan musuh mengejar pemain."""
        px, py = player_pos
        ang = math.atan2(py - self._y, px - self._x)
        self._x += math.cos(ang) * self._speed * dt
        self._y += math.sin(ang) * self._speed * dt
        self._blink += dt

    def draw(self, surf, is_target=False):
        """Menggambar visual musuh."""
        pos = (int(self._x), int(self._y))
        if is_target:
            pygame.draw.circle(surf, WHITE, pos, self._radius+6)
        
        pygame.draw.circle(surf, BLACK, pos, self._radius)
        pygame.draw.circle(surf, (90,0,0), pos, self._radius, 2)
        
        eye_y = int(self._y - 3 + math.sin(self._blink*4)*1.5)
        pygame.draw.circle(surf, RED, (int(self._x-6), eye_y), 3)
        pygame.draw.circle(surf, RED, (int(self._x+6), eye_y), 3)

# ========================================================================================
# 4. CONCRETE MONSTER CLASSES: Polymorphism (Method Overriding) [OOP Concept]
# ========================================================================================

class AddMonster(Monster):
    # Method Overriding: Mengubah implementasi generate_question untuk Penjumlahan
    def generate_question(self):
        a = random.randint(1,20)
        b = random.randint(1,20)
        self._question = f"{a} + {b} = ?"
        self._answer = a + b

class SubMonster(Monster):
    # Method Overriding: Mengubah implementasi untuk Pengurangan
    def generate_question(self):
        a = random.randint(5,25)
        b = random.randint(1,a)
        self._question = f"{a} - {b} = ?"
        self._answer = a - b

class MulMonster(Monster):
    # Method Overriding: Mengubah implementasi untuk Perkalian
    def generate_question(self):
        a = random.randint(2,12)
        b = random.randint(2,12)
        self._question = f"{a} × {b} = ?"
        self._answer = a * b

class DivMonster(Monster):
    # Method Overriding: Mengubah implementasi untuk Pembagian
    def generate_question(self):
        b = random.randint(2,10)
        a = b * random.randint(2,10)
        self._question = f"{a} ÷ {b} = ?"
        self._answer = a // b

class MixedMonster(Monster):
    # [OOP] Method Overriding: Mengubah implementasi untuk Operasi Campuran (3 Bilangan)
    def generate_question(self):
        ops = ['+', '-', '*']
        op1 = random.choice(ops)
        op2 = random.choice(ops)
        
        n1 = random.randint(2, 9)
        n2 = random.randint(2, 9)
        n3 = random.randint(2, 9)
        
        vis_op1 = '×' if op1 == '*' else op1
        vis_op2 = '×' if op2 == '*' else op2
        
        self._question = f"{n1} {vis_op1} {n2} {vis_op2} {n3} = ?"
        
        # Menghitung ekspresi string secara otomatis
        expression = f"{n1}{op1}{n2}{op2}{n3}"
        self._answer = eval(expression)

# ========================================================================================
# 5. CLASS BULLET & INPUT BOX (SUPPORT CLASSES)
# ========================================================================================
class Bullet:
    """Kelas untuk proyektil yang ditembakkan player."""
    def __init__(self, sx, sy, target:Monster, speed=700):
        self._x = sx
        self._y = sy
        self._target = target
        self._speed = speed
        self._alive = True
        
        # Menghitung vektor arah tembakan
        self._tx = target._x
        self._ty = target._y
        dx = self._tx - sx
        dy = self._ty - sy
        d = math.hypot(dx,dy) or 1
        self._dx = dx/d
        self._dy = dy/d

    def alive(self):
        return self._alive

    def update(self, dt):
        """Update posisi peluru."""
        if not self._alive: return
        self._x += self._dx * self._speed * dt
        self._y += self._dy * self._speed * dt
        if dist((self._x,self._y), (self._tx,self._ty)) < 6:
            self._alive = False

    def draw(self, surf):
        if not self._alive: return
        pygame.draw.circle(surf, ORANGE, (int(self._x), int(self._y)), 5)

    def check_hit(self):
        """Mengecek apakah peluru mengenai target."""
        if not self._alive: return False
        m = self._target
        if not m or not m.is_alive():
            self._alive = False
            return False
        if dist((self._x,self._y),(m._x,m._y)) <= m._radius + 4:
            self._alive = False
            m.hit() # Musuh terkena hit
            return True
        return False

class InputBox:
    """Kelas untuk menangani input keyboard dari pengguna."""
    def __init__(self, rect):
        self.rect = pygame.Rect(rect)
        self.text = ""
        self.font = pygame.font.SysFont("Arial",24)

    def handle_event(self, event):
        """Menangani event ketikan (angka, backspace, enter)."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                return "submit"
            else:
                if event.unicode.isdigit() or (event.unicode == "-" and len(self.text)==0):
                    self.text += event.unicode
    
    def clear(self):
        self.text = ""

    def draw(self, surf):
        """Menggambar kotak input dan teks di dalamnya."""
        panel = pygame.Surface((self.rect.w, self.rect.h), pygame.SRCALPHA)
        panel.fill(INPUT_BG)
        surf.blit(panel, self.rect)
        pygame.draw.rect(surf, WHITE, self.rect, 2)
        txt = self.font.render(self.text, True, WHITE)
        surf.blit(txt, (self.rect.x+8, self.rect.y+8))

# ========================================================================================
# 6. CLASS GAME (MAIN GAME ENGINE): Mengatur Alur Permainan, Scene, dan Logika Global
# ========================================================================================
class Game:
    def __init__(self):
        pygame.init()
        pygame.font.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Math Orb Shooter - Wave Edition")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 20)
        self.large_font = pygame.font.SysFont("Arial", 28, bold=True)
        self.title_font = pygame.font.SysFont("Arial", 50, bold=True)

        self.load_assets()
        
        # Sistem Leaderboard (JSON)
        self.leaderboard_file = os.path.join(DATA_DIR, "leaderboard.json")
        self.load_leaderboard()

        self.state = "MENU" # State Machine: MENU, PLAYING, GAMEOVER
        self.reset_game_vars()

    def load_assets(self):
        """Memuat gambar dan suara dari disk."""
        # Background
        if os.path.exists(BG_IMAGE):
            bg = pygame.image.load(BG_IMAGE).convert()
            self.background = pygame.transform.scale(bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
        else:
            self.background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            self.background.fill((20,30,20))

        # Hearts UI
        self.img_full = None
        self.img_empty = None
        try:
            if os.path.exists(HEART_FULL_IMG):
                self.img_full = pygame.transform.smoothscale(pygame.image.load(HEART_FULL_IMG).convert_alpha(), (64,64))
            if os.path.exists(HEART_EMPTY_IMG):
                self.img_empty = pygame.transform.smoothscale(pygame.image.load(HEART_EMPTY_IMG).convert_alpha(), (64,64))
        except: pass

        # Audio
        self.snd_shoot = None
        self.snd_hurt = None
        self.snd_gameover = None
        try:
            if os.path.exists(SHOOT_SOUND): self.snd_shoot = pygame.mixer.Sound(SHOOT_SOUND)
            if os.path.exists(HURT_SOUND): self.snd_hurt = pygame.mixer.Sound(HURT_SOUND)
            if os.path.exists(GAMEOVER_SOUND): self.snd_gameover = pygame.mixer.Sound(GAMEOVER_SOUND)
        except: pass

    def reset_game_vars(self):
        """Mereset variabel permainan ke kondisi awal (New Game)."""
        self.player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT - 100)
        self.monsters: List[Monster] = []
        self.bullets: List[Bullet] = []
        
        self.spawn_timer = 0
        self.input_box = InputBox((SCREEN_WIDTH - 200 + 10, 160, 180, 80))
        self.score = 0
        
        self.current_target: Optional[Monster] = None
        self.target_locked = False
        self.typing = False
        
        # Wave System [Fitur Tambahan dari presentasi sebelumnya] 
        self.game_time_elapsed = 0.0
        self.current_wave = 1
        self.wave_popup_timer = 2.0 
        self.spawn_interval = 3000 

    def load_leaderboard(self):
        try:
            with open(self.leaderboard_file,"r") as f:
                self.leaderboard = json.load(f)
        except:
            self.leaderboard = []

    def save_leaderboard(self):
        self.leaderboard.append({"score": self.score})
        self.leaderboard = sorted(self.leaderboard, key=lambda x:x["score"], reverse=True)[:10]
        with open(self.leaderboard_file,"w") as f:
            json.dump(self.leaderboard,f,indent=2)

    def play_sound(self, snd):
        if snd: snd.play()

    def update_wave_system(self, dt):
        """Mengatur logika perpindahan Wave dan kesulitan permainan."""
        self.game_time_elapsed += dt
        self.wave_popup_timer -= dt
        old_wave = self.current_wave
        
        if self.game_time_elapsed < WAVE_DURATION:
            self.current_wave = 1
            self.spawn_interval = 3000
        elif self.game_time_elapsed < WAVE_DURATION * 2:
            self.current_wave = 2
            self.spawn_interval = 2800 
        else:
            self.current_wave = 3
            self.spawn_interval = 2000 

        if self.current_wave != old_wave:
            self.wave_popup_timer = 2.5 

    def spawn_monster(self):
        """Memunculkan musuh berdasarkan Wave saat ini."""
        if len(self.monsters) >= MAX_MONSTERS: return

        # Logika posisi spawn acak
        side = random.choice(["left","right","top"])
        if side == "left":
            x = -30; y = random.randint(60, SCREEN_HEIGHT-120)
        elif side == "right":
            x = SCREEN_WIDTH+30; y = random.randint(60, SCREEN_HEIGHT-120)
        else:
            x = random.randint(40, SCREEN_WIDTH-260); y = -30

        monster_types = [AddMonster, SubMonster, MulMonster, DivMonster]
        
        # Logika probabilitas jenis musuh (Polymorphism in action)
        if self.current_wave == 1:
            kind = random.choice(monster_types)
        elif self.current_wave == 2:
            if random.random() < 0.2: kind = MixedMonster
            else: kind = random.choice(monster_types)
        else: 
            if random.random() < 0.5: kind = MixedMonster
            else: kind = random.choice(monster_types)

        if kind is AddMonster: speed = random.uniform(40, 60)       # Paling cepat (paling mudah)
        elif kind is SubMonster: speed = random.uniform(35, 55)     # Sedikit lebih pelan
        elif kind is MulMonster: speed = random.uniform(22, 35)     # Pelan
        elif kind is DivMonster: speed = random.uniform(20, 32)     # Semakin pelan
        elif kind is MixedMonster: speed = random.uniform(16, 28)   # Paling pelan (paling susah)
        else: speed = random.uniform(18, 30)

        if self.current_wave == 3: speed *= 1.3
        self.monsters.append(kind(x,y,speed))

    def find_nearest_monster(self):
        if not self.monsters:
            self.current_target = None
            return
        px, py = self.player.pos
        self.current_target = min(self.monsters, key=lambda m: dist((m._x,m._y),(px,py)))

    def submit_answer(self):
        """Memproses jawaban user saat menekan ENTER."""
        t = self.input_box.text.strip()
        if t == "": return
        try: v = int(t)
        except: return

        # --- Cari Monster yang Jawabannya Cocok ---
        target_found = None
        
        # Cek semua monster yang hidup
        for m in self.monsters:
            # Monster harus sudah masuk layar (tidak off-screen)
            if m._x > 0 and m._x < (SCREEN_WIDTH - 200) and m._y > 0:
                if m.get_answer() == v:
                    target_found = m
                    break # Kalo monster udah ketemu satu, langsung stop cari
        
        if target_found:
            # Tembak monster yang ditemukan
            self.bullets.append(Bullet(self.player._x, self.player._y, target_found))
            self.play_sound(self.snd_shoot)
            self.input_box.clear()
            self.typing = False
        else:
            # Jika salah, tidak melakukan apa-apa (text tetap ada)
            pass

    def update(self, dt):
        """Update logic utama permainan (Game Loop Logic)."""
        self.update_wave_system(dt)

        self.spawn_timer += dt*1000
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            self.spawn_monster()

        for m in self.monsters: m.update(dt, self.player.pos)
        
        self.find_nearest_monster()
        
        for b in self.bullets: b.update(dt)

        # Cek tumbukan peluru
        for b in list(self.bullets):
            if b.check_hit():
                self.score += 10 + (self.current_wave * 5) 
                self.target_locked = False
        
        if self.current_target and not self.current_target.is_alive():
            self.target_locked = False

        self.player.update(dt)
        
        # Cek player tertabrak monster
        for m in list(self.monsters):
            if dist((m._x,m._y),(self.player._x,self.player._y)) <= m._radius+12:
                if self.player.invincible <= 0:
                    self.player.hp -= 1
                    self.player.invincible = 1.0
                    self.play_sound(self.snd_hurt)
                    m._alive = False 
                    
                    if self.player.hp <= 0:
                        self.save_leaderboard()
                        self.play_sound(self.snd_gameover)
                        self.state = "GAMEOVER"

        self.monsters = [m for m in self.monsters if m.is_alive()]
        self.bullets = [b for b in self.bullets if b.alive()]

    # --- Bagian Rendering (Draw Methods) ---
    def draw_hearts(self):
        """Menggambar indikator nyawa (Health Bar)."""
        x0 = 10; y0 = 60; spacing = 40
        for i in range(self.player.max_hp):
            x = x0 + i*spacing
            img = self.img_full if i < self.player.hp else self.img_empty
            if img: self.screen.blit(img, (x,y0))
            else: pygame.draw.circle(self.screen, RED if i<self.player.hp else GRAY, (x+16,y0+16), 10)

    def draw_wave_bar(self):
        """Menggambar Progress Bar Wave di bagian atas."""
        bar_w = 240 
        bar_h = 4
        x_start = (SCREEN_WIDTH - bar_w) // 2
        y_pos = 40
        progress = min(self.game_time_elapsed / TOTAL_GAME_TIME, 1.0)
        current_x = x_start + int(progress * bar_w)

        pygame.draw.line(self.screen, GRAY, (x_start, y_pos), (x_start + bar_w, y_pos), bar_h)
        if progress > 0:
            pygame.draw.line(self.screen, RED, (x_start, y_pos), (current_x, y_pos), bar_h)
        
        points = [0, 0.33, 0.66, 1.0] 
        for p in points[:-1]: 
            px = x_start + int(p * bar_w)
            color = RED if px <= current_x else WHITE
            if px <= current_x: pygame.draw.circle(self.screen, color, (px, y_pos), 6) 
            else: pygame.draw.circle(self.screen, color, (px, y_pos), 6, 2) 

        pygame.draw.circle(self.screen, RED, (current_x, y_pos), 8)
        pygame.draw.circle(self.screen, WHITE, (current_x, y_pos), 10, 1)

        if self.wave_popup_timer > 0:
            wave_text = f"WAVE {self.current_wave} START!"
            txt_surf = self.title_font.render(wave_text, True, YELLOW)
            if int(self.wave_popup_timer * 5) % 2 == 0:
                self.screen.blit(txt_surf, (SCREEN_WIDTH//2 - txt_surf.get_width()//2, SCREEN_HEIGHT//2 - 100))

    def draw_right_panel(self):
        """Menggambar panel UI kanan (Score, Input Box, Leaderboard)."""
        panel = pygame.Surface((200,SCREEN_HEIGHT),pygame.SRCALPHA)
        panel.fill((0,0,0,140))
        self.screen.blit(panel, (SCREEN_WIDTH-200,0))

        t = self.large_font.render("Input Panel", True, WHITE)
        self.screen.blit(t, (SCREEN_WIDTH-200+12,20))
        
        sc = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(sc, (SCREEN_WIDTH-200+12,80))

        wv = self.font.render(f"Wave: {self.current_wave}", True, YELLOW)
        self.screen.blit(wv, (SCREEN_WIDTH-200+12,110))

        lb = self.font.render("Top Scores:", True, WHITE)
        self.screen.blit(lb, (SCREEN_WIDTH-200+12,250))

        for i,e in enumerate(self.leaderboard[:5]):
            s = self.font.render(f"{i+1}. {e['score']}", True, (200,200,200))
            self.screen.blit(s, (SCREEN_WIDTH-200+12,290+i*22))

        self.input_box.draw(self.screen)

    def draw_question_above_monster(self):
        """Menggambar kotak pertanyaan di atas monster (Multitarget & Anti-Ghosting)."""
        # Loop ke semua monster, bukan cuma current_target
        for m in self.monsters:
            if not m.is_alive(): continue
            
            # --- 1 & 2: Cek Posisi Layar ---
            # Soal tidak muncul jika monster masih di off-screen atau di balik Input Panel
            if m._x < 0 or m._x > (SCREEN_WIDTH - 200) or m._y < 0 or m._y > SCREEN_HEIGHT:
                continue

            q = m.get_question()
            
            # --- UI: Ukuran Kotak Dinamis ---
            text_surf = self.large_font.render(q, True, WHITE)
            w = text_surf.get_width() + 20 # Padding kiri kanan
            h = 36
            
            # Posisi kotak tepat di atas monster
            x = int(m._x - w//2)
            y = int(m._y - m._radius - h - 10) 

            # Gambar Kotak
            box = pygame.Surface((w,h), pygame.SRCALPHA)
            box.fill((0,0,0, 180)) # Background
            
            # Outline kotak (Warna Kuning jika dia target terdekat)
            border_color = YELLOW if m == self.current_target else WHITE
            pygame.draw.rect(box, border_color, (0,0,w,h), 2, border_radius=8)
            
            # Tulis Teks
            box.blit(text_surf, (10, 2))
            self.screen.blit(box, (x,y))

    def process_events(self):
        """Menangani input global dan manajemen Scene."""
        dt = self.clock.tick(FPS)/1000
        
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            
            # Switch case manual untuk State Machine
            if self.state == "PLAYING":
                r = self.input_box.handle_event(e)
                if r == "submit": self.submit_answer()
            
            elif self.state == "MENU":
                if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                    self.reset_game_vars()
                    self.state = "PLAYING"
            
            elif self.state == "GAMEOVER":
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_r: # Restart
                        self.reset_game_vars()
                        self.state = "PLAYING"
                    elif e.key == pygame.K_q: # Quit
                        pygame.quit(); sys.exit()

        if self.state == "PLAYING":
            keys = pygame.key.get_pressed()
            dx = (-1 if keys[pygame.K_LEFT] else 0) + (1 if keys[pygame.K_RIGHT] else 0)
            self.player.move(dx, dt)
            self.typing = len(self.input_box.text) > 0
            if self.typing and self.current_target:
                self.target_locked = True
                
        return dt

    def draw_menu(self):
        self.screen.fill((20, 30, 40))
        title = self.title_font.render("MATH ORB SHOOTER", True, WHITE)
        sub = self.font.render("Press SPACE to Start", True, YELLOW)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, SCREEN_HEIGHT//2 - 50))
        self.screen.blit(sub, (SCREEN_WIDTH//2 - sub.get_width()//2, SCREEN_HEIGHT//2 + 20))
        pygame.display.flip()

    def draw_gameover(self):
        over_surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        over_surf.fill((0,0,0,50)) 
        self.screen.blit(over_surf, (0,0))
        
        t = self.title_font.render("GAME OVER", True, RED)
        sc = self.large_font.render(f"Final Score: {self.score}", True, WHITE)
        opt = self.font.render("[R] Restart   |   [Q] Quit", True, YELLOW)
        
        self.screen.blit(t, (SCREEN_WIDTH//2 - t.get_width()//2, SCREEN_HEIGHT//2 - 60))
        self.screen.blit(sc, (SCREEN_WIDTH//2 - sc.get_width()//2, SCREEN_HEIGHT//2))
        self.screen.blit(opt, (SCREEN_WIDTH//2 - opt.get_width()//2, SCREEN_HEIGHT//2 + 60))
        pygame.display.flip()

    def run(self):
        """Main Loop dari aplikasi."""
        while True:
            dt = self.process_events()

            if self.state == "MENU":
                self.draw_menu()
            elif self.state == "PLAYING":
                self.update(dt)
                self.screen.blit(self.background, (0,0))
                for m in self.monsters: m.draw(self.screen, is_target=(m is self.current_target))
                self.player.draw(self.screen)
                for b in self.bullets: b.draw(self.screen)
                self.draw_hearts()
                self.draw_wave_bar() 
                self.draw_question_above_monster()
                self.draw_right_panel()
                pygame.display.flip()
            elif self.state == "GAMEOVER":
                self.draw_gameover()

if __name__ == "__main__":
    Game().run()