import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
import cv2, pytesseract, re, numpy as np
from tkinter import Tk, filedialog, Button, Text, END
from googletrans import Translator
from tempfile import NamedTemporaryFile

translator = Translator()

def ocr_image(file_path):
    img = cv2.imread(file_path)
    txt = pytesseract.image_to_string(img, lang='eng')
    return " ".join(re.findall(r"[A-Za-z']+", txt))

def ocr_video(file_path, step=15):
    cap = cv2.VideoCapture(file_path)
    out = []
    i = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        if i % step == 0:
            txt = pytesseract.image_to_string(frame, lang='eng')
            out += re.findall(r"[A-Za-z']+", txt)
        i += 1
    cap.release()
    return " ".join(out)

def process_file():
    file_path = filedialog.askopenfilename()
    if not file_path: return
    if file_path.lower().endswith(('.png','.jpg','.jpeg')):
        english_text = ocr_image(file_path)
    else:
        english_text = ocr_video(file_path)
    text_box.delete(1.0, END)
    text_box.insert(END, "Extracted English:\n" + (english_text or "_None_") + "\n")
    if english_text:
        translated = translator.translate(english_text, dest='hi').text
        text_box.insert(END, "\nTranslated (hi):\n" + translated)

# GUI
root = Tk()
root.title("English OCR → Translate")
Button(root, text="Upload Image/Video", command=process_file).pack()
text_box = Text(root, height=20, width=80)
text_box.pack()
root.mainloop()

