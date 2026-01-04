from pypdf import PdfReader, PdfWriter
import os

# --- CONFIGURATION ---
FRONT_FILE = "PB_FRONTS_TRIM.pdf"
BACK_FILE = "PB_BACKS_TRIM.pdf"
OUTPUT_FILE = "PB_COMPLETE_INTERLEAVED.pdf"

# Check if files exist
if not os.path.exists(FRONT_FILE) or not os.path.exists(BACK_FILE):
    print(f"ERROR: Could not find '{FRONT_FILE}' or '{BACK_FILE}'.")
    print("Please run the generation script first.")
    exit()

def interleave_pdfs():
    # Open both files
    reader_fronts = PdfReader(FRONT_FILE)
    reader_backs = PdfReader(BACK_FILE)
    writer = PdfWriter()

    # Get page counts
    count_fronts = len(reader_fronts.pages)
    count_backs = len(reader_backs.pages)

    # Validation
    if count_fronts != count_backs:
        print(f"WARNING: Page counts do not match! Fronts: {count_fronts}, Backs: {count_backs}")
        print("Stopping to prevent misalignment.")
        return

    print(f"Interleaving {count_fronts} cards (Total {count_fronts * 2} pages)...")

    # Loop through and add Front then Back for each card
    for i in range(count_fronts):
        # Add Front Page
        writer.add_page(reader_fronts.pages[i])
        # Add Back Page
        writer.add_page(reader_backs.pages[i])

    # Save the result
    with open(OUTPUT_FILE, "wb") as f_out:
        writer.write(f_out)

    print(f"SUCCESS! Created '{OUTPUT_FILE}'")
    print("Order: Front 1, Back 1, Front 2, Back 2, etc.")

if __name__ == "__main__":
    interleave_pdfs()