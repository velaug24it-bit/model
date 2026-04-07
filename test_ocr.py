import pickle
import easyocr
from gtts import gTTS
import os

# =========================
# STEP 1: Load .pkl model
# =========================
pkl_path = r"C:\Users\velr0\Downloads\ocr_reader.pkl"

try:
    with open(pkl_path, "rb") as f:
        reader = pickle.load(f)
    print("✅ PKL Model Loaded Successfully")
except Exception as e:
    print("❌ Failed to load PKL model:", e)
    
    # Fallback (important)
    print("⚡ Using EasyOCR directly instead...")
    reader = easyocr.Reader(['ta','hi','en'])

# =========================
# STEP 2: Give Image Path
# =========================
image_path = r"C:\Users\velr0\Downloads\hi-66277.jpg"

if not os.path.exists(image_path):
    print("❌ Image not found. Check path.")
    exit()

# =========================
# STEP 3: OCR Processing
# =========================
result = reader.readtext(image_path)

# =========================
# STEP 4: Print Output
# =========================
print("\n📄 Detected Text:")
full_text = ""

for (bbox, text, prob) in result:
    print(f"➡ {text} (Confidence: {prob:.2f})")
    full_text += text + " "

# =========================
# STEP 5: Voice Output
# =========================
if full_text.strip() != "":
    print("\n🔊 Converting to speech...")

    # Auto language detect (simple)
    lang = 'ta' if any('\u0B80' <= ch <= '\u0BFF' for ch in full_text) else 'hi'

    tts = gTTS(text=full_text, lang=lang)
    tts.save("output.mp3")

    os.system("start output.mp3")  # Windows

else:
    print("❌ No text detected")