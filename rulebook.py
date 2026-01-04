from weasyprint import HTML, CSS

# --- CONFIGURATION ---
OUTPUT_FILENAME = "PB_RULEBOOK_FINAL.pdf"

# --- THE CORRECTED HTML CONTENT ---
# I have removed the '@media print' block that was hiding the backgrounds.
# I also added specific @page rules to ensure it fits on A5/A4 paper perfectly.

html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Peak Bengaluru - Rulebook</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;700&family=Roboto:wght@400;700&display=swap" rel="stylesheet">
    <style>
        /* PDF PAGE SETUP */
        @page {
            size: A5; /* Nicely compact for a game box */
            margin: 0;
        }

        :root {
            --auto-yellow: #FFD700;
            --forest-green: #228B22;
            --tech-black: #1a1a1a;
            --circuit-grey: #e0e0e0;
        }

        body {
            font-family: 'Roboto', sans-serif;
            line-height: 1.4;
            color: var(--tech-black);
            margin: 0;
            padding: 0;
            background-color: #fff;
            /* Ensure background prints */
            -webkit-print-color-adjust: exact; 
            print-color-adjust: exact; 
        }

        /* The Main Page Container */
        .container {
            width: 100%;
            height: 100%; /* Fill the PDF page */
            box-sizing: border-box;
            border: 8px solid var(--tech-black); /* Thicker border for PDF */
            padding: 25px;
            position: relative;
            
            /* The Grid Background */
            background-image: 
                linear-gradient(to right, var(--circuit-grey) 1px, transparent 1px),
                linear-gradient(to bottom, var(--circuit-grey) 1px, transparent 1px);
            background-size: 20px 20px;
            background-color: #fff;
        }

        /* Decorative Circuit Borders (Top and Bottom) */
        .container::before {
            content: '';
            position: absolute;
            top: -10px; left: 30px; right: 30px; height: 6px;
            background: var(--forest-green);
            border-bottom: 2px dashed var(--auto-yellow);
            z-index: 10;
        }
        .container::after {
            content: '';
            position: absolute;
            bottom: -10px; left: 30px; right: 30px; height: 6px;
            background: var(--auto-yellow);
            border-top: 2px dashed var(--forest-green);
            z-index: 10;
        }

        /* Typography */
        h1.title {
            font-family: 'Roboto Mono', monospace;
            font-size: 2.2rem;
            margin: 10px 0 5px 0;
            text-align: center;
            text-transform: uppercase;
            letter-spacing: -1px;
            color: var(--tech-black);
            text-shadow: 3px 3px 0px var(--auto-yellow), -2px -2px 0px var(--forest-green);
        }

        p.subtitle {
            text-align: center;
            font-family: 'Roboto Mono', monospace;
            font-weight: bold;
            font-size: 0.9rem;
            margin-top: 0;
            border-bottom: 3px double var(--tech-black);
            padding-bottom: 10px;
            margin-bottom: 20px;
        }

        /* Content Sections */
        .section {
            margin-bottom: 20px;
            padding: 12px;
            border: 2px solid var(--tech-black);
            background: #fff;
            box-shadow: 4px 4px 0px rgba(0,0,0,0.1);
        }

        h2.section-header {
            font-family: 'Roboto Mono', monospace;
            background: var(--tech-black);
            color: var(--auto-yellow);
            font-size: 1rem;
            padding: 4px 8px;
            margin: -12px -12px 10px -12px; /* Pull outside the padding */
            display: inline-block;
            border-bottom: 3px solid var(--forest-green);
            text-transform: uppercase;
        }

        p, li { font-size: 0.85rem; }

        .highlight-box {
            background-color: #f4f4f4;
            border-left: 4px solid var(--forest-green);
            padding: 10px;
            font-family: 'Roboto Mono', monospace;
            font-size: 0.75rem;
            margin-top: 5px;
        }

        /* Gameplay Steps */
        .step {
            display: flex;
            align-items: flex-start;
            margin-bottom: 8px;
            padding-bottom: 8px;
            border-bottom: 1px dashed #ccc;
        }
        .step:last-child { border-bottom: none; }
        
        .step-number {
            background: var(--auto-yellow);
            color: var(--tech-black);
            font-family: 'Roboto Mono', monospace;
            font-weight: bold;
            font-size: 0.8rem;
            width: 20px;
            height: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 50%;
            margin-right: 10px;
            border: 2px solid var(--tech-black);
            flex-shrink: 0;
        }

        /* Footer / QR */
        .credit-section {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 15px;
            border-top: 2px solid var(--tech-black);
            padding-top: 15px;
            background: #f9f9f9;
            padding: 10px;
            border: 2px dashed var(--tech-black);
        }
        
        .credit-text {
            font-size: 0.75rem;
            width: 60%;
        }
        
        .qr-block {
            width: 35%;
            text-align: right;
        }
        
        .qr-code-img {
            width: 80px;
            height: 80px;
            border: 2px solid var(--tech-black);
            display: inline-block;
            background-image: url('https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=https://gemini.google.com');
            background-size: cover;
        }
        
        .powered-by {
            font-family: 'Roboto Mono', monospace;
            font-weight: bold;
            font-size: 0.7rem;
            margin-top: 5px;
            display: block;
        }

    </style>
</head>
<body>

<div class="container">
    <h1 class="title">PEAK BENGALURU</h1>
    <p class="subtitle">Official Rulebook v1.0 // 404: Rules Not Found</p>

    <div class="section">
        <h2 class="section-header">// SYSTEM ORIGIN</h2>
        <div class="highlight-box">
            <strong>DEVELOPER LOG:</strong><br>
            This game was generated by <strong>Shashwat</strong> (Prompt Engineer) and <strong>Gemini 3 Pro</strong> (AI Overlord). 
            <br>Minimal human input. Maximum AI output.
        </div>
    </div>

    <div class="section">
        <h2 class="section-header">// SETUP</h2>
        <ul style="margin: 0; padding-left: 20px;">
            <li><strong>30 GREEN CARDS:</strong> The Prompts.</li>
            <li><strong>70 YELLOW CARDS:</strong> The Answers.</li>
        </ul>
        <p style="margin-bottom:0; margin-top:5px;"><strong>TO START:</strong> Deal <strong>7 Yellow Cards</strong> to each player. Pick a "CEO" (Card Czar) to start.</p>
    </div>

    <div class="section">
        <h2 class="section-header">// THE LOOP</h2>
        
        <div class="step">
            <div class="step-number">1</div>
            <div>CEO reads a <strong>Green Card</strong>.</div>
        </div>
        <div class="step">
            <div class="step-number">2</div>
            <div>Players pass their funniest <strong>Yellow Card</strong> face-down.</div>
        </div>
        <div class="step">
            <div class="step-number">3</div>
            <div>CEO reads them aloud & picks a winner. Winner keeps the Green Card.</div>
        </div>
        <div class="step">
            <div class="step-number">4</div>
            <div>Draw back to 7. Rotate CEO role. Repeat.</div>
        </div>
    </div>

    <div class="credit-section">
        <div class="credit-text">
            <strong>WIN CONDITION:</strong><br>
            First player to collect <strong>7 Green Cards</strong> wins the "Funding Round" and is technically legally required to buy the next round of drinks.
        </div>
        <div class="qr-block">
            <div class="qr-code-img"></div>
            <span class="powered-by">POWERED BY GEMINI<br>>>> gemini.google.com</span>
        </div>
    </div>

</div>

</body>
</html>
"""

# --- GENERATE PDF ---
print("Generating PDF Rulebook...")
try:
    # Generate PDF (using 'string' to pass the HTML content directly)
    HTML(string=html_content).write_pdf(OUTPUT_FILENAME)
    print(f"SUCCESS! Created '{OUTPUT_FILENAME}'")
    print("This PDF is sized for A5 paper (standard booklet size).")
except Exception as e:
    print(f"ERROR: {e}")
    print("Note: If you get an error about 'GTK' or 'dll', you may need to install the GTK3 runtime for Windows.")