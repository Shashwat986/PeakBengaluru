from fpdf import FPDF
import os

# --- CONFIGURATION ---
# Full PDF Size (Bleed Size)
CARD_WIDTH = 63.5  # mm
CARD_HEIGHT = 88.9 # mm

# The industry standard cut line is usually 3mm from the edge
BLEED_SIZE = 3

# Front Text Margin
MARGIN = 6
LOGO_SIZE = 25

# --- COLOR DEFINITIONS ---

# FRONT COLORS (Vibrant)
FRONT_GREEN_BG = (34, 139, 34)   # Forest Green
FRONT_YELLOW_BG = (255, 215, 0)  # Sunflower Yellow
TEXT_WHITE = (255, 255, 255)
TEXT_BLACK = (0, 0, 0)

# BACK COLORS (Deep - Requested by user)
BACK_GREEN_BG = (5, 104, 50)     # Deep Green
BACK_YELLOW_BG = (250, 198, 1)   # Deep Yellow

# --- FILES ---
TINY_LOGO_FILE = "tiny_logo.png"
GREEN_BACK_FILE = "green_back.png"
YELLOW_BACK_FILE = "yellow_back.png"

# Validation
required_files = [TINY_LOGO_FILE, GREEN_BACK_FILE, YELLOW_BACK_FILE]
if not all(map(os.path.exists, required_files)):
    print(f"ERROR: Missing files. Ensure {required_files} exist.")
    exit()

# --- CLASS: FRONT PDF ---
class CardFrontPDF(FPDF):
    def header(self): pass
    def footer(self):
        # Draw Cut Lines (Crop Marks) to visualize the trim area
        self.set_draw_color(200, 200, 200)
        self.set_line_width(0.1)
        # Top Left
        self.line(0, BLEED_SIZE, BLEED_SIZE, BLEED_SIZE)
        self.line(BLEED_SIZE, 0, BLEED_SIZE, BLEED_SIZE)
        # Bottom Right
        self.line(CARD_WIDTH-BLEED_SIZE, CARD_HEIGHT, CARD_WIDTH, CARD_HEIGHT-BLEED_SIZE)
        self.line(CARD_WIDTH, CARD_HEIGHT-BLEED_SIZE, CARD_WIDTH-BLEED_SIZE, CARD_HEIGHT-BLEED_SIZE)

    def add_front(self, text, card_type="green"):
        self.add_page()

        if card_type == "green":
            self.set_fill_color(*FRONT_GREEN_BG)
            self.set_text_color(*TEXT_WHITE)
        else: # yellow
            self.set_fill_color(*FRONT_YELLOW_BG)
            self.set_text_color(*TEXT_BLACK)

        self.rect(0, 0, CARD_WIDTH, CARD_HEIGHT, 'F')

        # Text Logic
        self.set_font("Helvetica", 'B', 15)
        lines = self.multi_cell(CARD_WIDTH - (MARGIN*2), 8, text, align='L', split_only=True)
        num_lines = len(lines)
        total_text_height = num_lines * 8
        y_start = (CARD_HEIGHT - total_text_height) / 2

        self.set_xy(MARGIN, y_start)
        self.multi_cell(CARD_WIDTH - (MARGIN*2), 8, text, align='L')

        # Tiny Logo
        logo_x = (CARD_WIDTH - LOGO_SIZE) / 2
        logo_y = CARD_HEIGHT - MARGIN - LOGO_SIZE + 2
        self.image(TINY_LOGO_FILE, x=logo_x, y=logo_y, w=LOGO_SIZE, h=LOGO_SIZE)


# --- CLASS: BACK PDF (Trim-to-Fit) ---
class CardBackPDF(FPDF):
    def header(self): pass
    def footer(self): pass

    def add_back_trim_fit(self, image_path, bg_color):
        self.add_page()

        # 1. Fill the ENTIRE page (including bleed) with the solid color
        # This ensures that if the blade slips, the edge is green/yellow, not white.
        self.set_fill_color(*bg_color)
        self.rect(0, 0, CARD_WIDTH, CARD_HEIGHT, 'F')

        # 2. Calculate the "Safe Area" inside the cut lines
        safe_x = BLEED_SIZE
        safe_y = BLEED_SIZE
        safe_w = CARD_WIDTH - (BLEED_SIZE * 2)
        safe_h = CARD_HEIGHT - (BLEED_SIZE * 2)

        # 3. Place and STRETCH the image to fill the safe area exactly
        self.image(image_path, x=safe_x, y=safe_y, w=safe_w, h=safe_h)


# --- CONTENT LISTS ---
prompts = [
    "The only thing holding this city together is ______.",
    "I got rejected for a flat in Indiranagar because of ______.",
    "Forget the traffic, the real problem in Bengaluru is ______.",
    "The real reason my startup burned $1M was ______.",
    "What is actually causing the water crisis?",
    "I came to Bengaluru for a job, but stayed for ______.",
    "Rameshwaram's Ghee Podi Idli actually tastes like ______.",
    "Before I die, I want to experience ______ just once.",
    "The only thing higher than my rent is ______.",
    "______: Still better than Silk Board traffic.",
    "To save money, I have decided to replace dinner with ______.",
    "The true sign you are a 'Peak Bengaluru' techie is ______.",
    "The real reason the VC ghosted my email is ______.",
    "In a fight between HSR and Koramangala, the winner gets ______.",
    "My therapist says my biggest issue is my addiction to ______.",
    "______: The real reason the Metro is taking so long.",
    "Instead of a Diwali bonus, HR gave us ______.",
    "My pitch deck was perfect, until the investor asked about ______.",
    "What do South Indians hate most about people moving here?",
    "My toxic trait is thinking I deserve ______.",
    "The newest filter at Third Wave Coffee tastes like ______.",
    "______: A better investment than crypto right now.",
    "The only thing that can cancel a team standup meeting is ______.",
    "What is the real reason nobody comes to the office on Fridays?",
    "______: Not yet available on Blinkit, but coming soon.",
    "The code works perfectly, except for the part involving ______.",
    "My ex left me for ______.",
    "What is the wildest thing you can do in Whitefield?",
    "A 10-month security deposit is fair in exchange for ______.",
    "______: The next big thing to disrupt the 'chai-sutta' break."
]

answers = [
    "A founder with a God complex.", "An inflated pre-seed valuation.",
    "Layoffs via a Zoom call.", "CRED coins.",
    "Another AI wrapper startup.", "A LinkedIn 'Top Voice' influencer.",
    "Saying 'Let's circle back'.", "A company hoodie worn at a wedding.",
    "Traffic police with a UPI QR Code.", "Useless ESOPs.",
    "A coworking space with terrible Wi-Fi.", "A pitch deck with zero numbers.",
    "Hiring 'rockstars' only.", "Mental health leave in Goa.",
    "Pure vibes, zero revenue.", "The HR department.",
    "A standup meeting that could have been an email.",
    "The Silk Board Junction.", "An auto driver saying 'No'.",
    "The never-ending Metro construction.", "A Rapido Captain on a sportbike.",
    "Walking because it's faster.", "A pothole the size of a small car.",
    "The trek to the Airport.", "A 800rs Uber surge price.",
    "Driving on the footpath.", "Whitefield (Does it exist?).",
    "Traffic police at the month-end.", "The ghost of the ORR bus lane.",
    "The smell of the Bellandur Lake froth.", "A startup that is basically just a WhatsApp group.",
    "Getting lost in IKEA.", "Filter coffee in a whiskey glass.",
    "A 400rs Dosa.", "The queue at Rameshwaram Cafe.",
    "A weekend trip to Coorg.", "Saying 'Kannad Gothilla' proudly.",
    "Asking someone to 'Swalpa Adjust Maadi'.", "A techie with a man-bun.",
    "A 3 AM Empire Hotel craving.", "Toit on a Friday night.",
    "Discussing CTC on a first date.", "House hunting interviews.",
    "Broccoli in Sambar.", "Getting rejected for being single.",
    "Bob's Bar.", "Old Monk & Thums Up.",
    "Pretending to like sour craft beer.", "The 10 PM music deadline.",
    "Ordering breakfast on Swiggy at 4 PM.", "Power cuts during IPL.",
    "A water tanker mafia boss.", "Buying one banana on Blinkit.",
    "A Hinge date who only talks crypto.", "The lovely weather.",
    "Wearing a winter jacket at 23C.", "Leaving the pub exactly at 12:55 AM.",
    "Avocado toast.", "Third Wave Coffee.",
    "Google Maps showing a red line forever.", "A landlord who spies on you.",
    "Stealing office snacks.", "Matching with your boss on a dating app.",
    "North Indians complaining about food.", "South Indians complaining about Hindi.",
    "A standup comedian mocking engineers.", "Actually owning a house.",
    "The fear of moving back to Delhi/Mumbai.", "An existential crisis at age 25.",
    "Generational wealth."
]

# --- EXECUTION ---

pdf_fronts = CardFrontPDF(orientation='P', unit='mm', format=(CARD_WIDTH, CARD_HEIGHT))
pdf_fronts.set_auto_page_break(False)

pdf_backs = CardBackPDF(orientation='P', unit='mm', format=(CARD_WIDTH, CARD_HEIGHT))
pdf_backs.set_auto_page_break(False)

# Build Deck
game_deck = []
# Green Prompts
for card_text in prompts:
    game_deck.append({
        'text': card_text,
        'type': 'green',
        'back_img': GREEN_BACK_FILE,
        'back_color': BACK_GREEN_BG
    })
# Yellow Answers
for card_text in answers:
    game_deck.append({
        'text': card_text,
        'type': 'yellow',
        'back_img': YELLOW_BACK_FILE,
        'back_color': BACK_YELLOW_BG
    })
# Blanks (4 each)
for _ in range(4):
    game_deck.append({'text': "_______________________", 'type': 'green', 'back_img': GREEN_BACK_FILE, 'back_color': BACK_GREEN_BG})
for _ in range(4):
    game_deck.append({'text': "_______________________", 'type': 'yellow', 'back_img': YELLOW_BACK_FILE, 'back_color': BACK_YELLOW_BG})

# Generate
print(f"Generating {len(game_deck)} cards...")

for card in game_deck:
    # Front
    pdf_fronts.add_front(card['text'], card_type=card['type'])
    # Back (Trim-to-Fit Logic)
    pdf_backs.add_back_trim_fit(card['back_img'], card['back_color'])

# Output
pdf_fronts.output("PB_FRONTS_TRIM.pdf")
pdf_backs.output("PB_BACKS_TRIM.pdf")

print("SUCCESS!")
print("1. PB_FRONTS_TRIM.pdf created")
print("2. PB_BACKS_TRIM.pdf created (Image fitted exactly inside cut lines)")
