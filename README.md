# 🖼️ Image to PDF Converter (Python)

This simple Python script converts multiple image files into a single **PDF document** using the **Pillow (PIL)** library.  
It’s lightweight, easy to use, and works completely offline.

---

## 📜 Features
- Converts two (or more) image files into one PDF.  
- Supports `.png`, `.jpg`, `.jpeg`, and other common image formats.  
- Maintains image quality while combining pages.  
- Works without internet connection.  

---

## 🧰 Requirements
Before running the script, make sure you have **Python** and **Pillow** installed.

### Install Pillow:
```bash
pip install pillow
```

---

## 🚀 Usage

1. Place your image files (e.g. `page1.png`, `page2.png`) in the same folder as the script.  
2. Edit the script if you want to add more pages or change filenames.  
3. Run the script:

```bash
python image_to_pdf.py
```

After running, a new file named **`output.pdf`** will be created in the same directory.

---

## 🧩 Code Explanation

```python
from PIL import Image

# Step 1: Open two image files
image1 = Image.open("page1.png")
image2 = Image.open("page2.png")

# Step 2: Convert both to RGB (PDFs need RGB mode)
image1 = image1.convert("RGB")
image2 = image2.convert("RGB")

# Step 3: Add second image to a list
image_list = [image2]

# Step 4: Save as one PDF
image1.save("output.pdf", save_all=True, append_images=image_list)

print("✅ PDF created successfully: output.pdf")
```

- **`Image.open()`** loads image files.  
- **`convert("RGB")`** ensures they’re in the correct color mode for PDF.  
- **`save_all=True`** and **`append_images=`** combine multiple images into one PDF.  
- The output file `output.pdf` contains both pages in order.

---

## 🧠 Tips
- You can add more pages by appending more images:
  ```python
  image_list = [image2, image3, image4]
  ```
- File names can be changed to match your own images.
- Works great for scanned notes, receipts, or document pages.

---

## 📄 Example Output
If you have:
```
page1.png
page2.png
```
You’ll get:
```
output.pdf
```
containing both images as pages.

---

## 🧑‍💻 Author
**Pythonista**  
Made with ❤️ using Python and Pillow.
