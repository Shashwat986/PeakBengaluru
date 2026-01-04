from fpdf import FPDF
import os

# --- CONFIGURATION ---
# Vertical Bridge Card Size (including bleed for professional cutting)
CARD_WIDTH = 63.5  # mm (2.5 inches)
CARD_HEIGHT = 88.9 # mm (3.5 inches)
MARGIN = 6
LOGO_SIZE = 25 # mm (size of the tiny logo at bottom)

# Define RGB Colors
GREEN_BG = (34, 139, 34)   # Forest Green
YELLOW_BG = (255, 215, 0)  # Sunflower/Auto Yellow
WHITE_TXT = (255, 255, 255)
BLACK_TXT = (0, 0, 0)

# --- IMAGE FILES MUST EXIST ---
TINY_LOGO_FILE = "tiny_logo.png"
# NOTE: Updated filenames for new color scheme
GREEN_BACK_FILE = "green_back.png"
YELLOW_BACK_FILE = "yellow_back.png"

# Basic validation
required_files = [TINY_LOGO_FILE, GREEN_BACK_FILE, YELLOW_BACK_FILE]
if not all(map(os.path.exists, required_files)):
    print(f"ERROR: Missing image files. Please ensure these exist: {required_files}")
    exit()


# --- FRONT OF CARD PDF CLASS ---
class CardFrontPDF(FPDF):
    def header(self):
        pass
    def footer(self):
        # Draw faint cut marks (crop marks)
        self.set_draw_color(220, 220, 220)
        self.set_line_width(0.1)
        self.line(0, 3, 3, 3) # TL horiz
        self.line(3, 0, 3, 3) # TL vert
        self.line(CARD_WIDTH-3, CARD_HEIGHT, CARD_WIDTH, CARD_HEIGHT-3) # BR vert
        self.line(CARD_WIDTH, CARD_HEIGHT-3, CARD_WIDTH-3, CARD_HEIGHT-3) # BR horiz

    def add_front(self, text, card_type="green"):
        self.add_page()

        # 1. Set Colors based on type
        if card_type == "green":
            self.set_fill_color(*GREEN_BG) # Unpack RGB tuple
            self.set_text_color(*WHITE_TXT)
        else: # yellow
            self.set_fill_color(*YELLOW_BG) # Unpack RGB tuple
            self.set_text_color(*BLACK_TXT)

        # Draw Background Rect
        self.rect(0, 0, CARD_WIDTH, CARD_HEIGHT, 'F')

        # 2. Main Text Logic (Centered)
        self.set_font("Helvetica", 'B', 15)

        lines = self.multi_cell(CARD_WIDTH - (MARGIN*2), 8, text, align='L', split_only=True)
        num_lines = len(lines)
        line_height = 8
        total_text_height = num_lines * line_height

        y_start = (CARD_HEIGHT - total_text_height) / 2

        self.set_xy(MARGIN, y_start)
        self.multi_cell(CARD_WIDTH - (MARGIN*2), line_height, text, align='L')

        # 3. Tiny Logo at Bottom Center
        logo_x = (CARD_WIDTH - LOGO_SIZE) / 2
        logo_y = CARD_HEIGHT - MARGIN - LOGO_SIZE + 2
        self.image(TINY_LOGO_FILE, x=logo_x, y=logo_y, w=LOGO_SIZE, h=LOGO_SIZE)


# --- BACK OF CARD PDF CLASS ---
class CardBackPDF(FPDF):
    def header(self): pass
    def footer(self): pass

    def add_back(self, image_path):
        self.add_page()
        # Full bleed image covering the entire card canvas
        self.image(image_path, x=0, y=0, w=CARD_WIDTH, h=CARD_HEIGHT)


# --- CONTENT LISTS (Final Patched) ---
# These will become GREEN cards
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
    "Why did the VC really ghost my email?",
    "In a fight between HSR and Koramangala, the winner gets ______.",
    "My therapist says my biggest issue is my addiction to ______.",
    "______: The real reason the Metro is taking so long.",
    "Instead of a Diwali bonus, HR gave us ______.",
    "What do North Indians miss most when they move here?",
    "What do South Indians hate most about people moving here?",
    "My toxic trait is thinking I deserve ______.",
    "The newest filter at Third Wave Coffee tastes like ______.",
    "______: A better investment than crypto right now.",
    "The only thing that can unite a team standup meeting is ______.",
    "What did the auto driver demand instead of the meter fare?",
    "______: Not yet available on Blinkit, but coming soon.",
    "The code works perfectly, except for the part involving ______.",
    "My ex left me for ______.",
    "What is the most dangerous thing you can do in Whitefield?",
    "A 10-month security deposit is fair in exchange for ______.",
    "______: The next big thing to disrupt the 'chai-sutta' break."
]

# These will become YELLOW cards
answers = [
    "A founder with a God complex.", "An inflated pre-seed valuation.",
    "Layoffs via a Zoom call.", "CRED coins.",
    "Another AI wrapper startup.", "A LinkedIn 'Top Voice' influencer.",
    "Saying 'Let's circle back'.", "A company hoodie worn at a wedding.",
    "Disrupting the disruption.", "Useless ESOPs.",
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
    "The smell of the Bellandur Lake froth.", "An electronic toll gate that doesn't work.",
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

# Combined main loop to ensure order stays perfect
game_deck = []
# Add Green Prompts
for card_text in prompts:
    game_deck.append({'text': card_text, 'type': 'green', 'back_img': GREEN_BACK_FILE})
# Add Yellow Answers
for card_text in answers:
    game_deck.append({'text': card_text, 'type': 'yellow', 'back_img': YELLOW_BACK_FILE})
# Add Blanks (4 of each)
for _ in range(4):
    game_deck.append({'text': "_______________________", 'type': 'green', 'back_img': GREEN_BACK_FILE})
for _ in range(4):
    game_deck.append({'text': "_______________________", 'type': 'yellow', 'back_img': YELLOW_BACK_FILE})

# Generate pages in lockstep
print(f"Generating {len(game_deck)} cards (Green & Yellow theme)...")
for card in game_deck:
    # Add to Front PDF
    pdf_fronts.add_front(card['text'], card_type=card['type'])
    # Add to Back PDF
    pdf_backs.add_back(card['back_img'])

# Output files
pdf_fronts.output("PB_FRONTS_GY.pdf")
pdf_backs.output("PB_BACKS_GY.pdf")

print("SUCCESS!")
print("Generated 'PB_FRONTS_GY.pdf' (Green/Yellow fronts with logo)")
print("Generated 'PB_BACKS_GY.pdf' (Image sides ordered to match)")
