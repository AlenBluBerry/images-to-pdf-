from PIL import Image

# Step 1: Open the two image files
image1 = Image.open("page1.png")
image2 = Image.open("page2.png")

# Step 2: Convert both images to RGB mode (required for saving as PDF)
image1 = image1.convert("RGB")
image2 = image2.convert("RGB")

# Step 3: Create a list of images to include in the PDF (after the first one)
image_list = [image2]

# Step 4: Save the first image as a PDF, and append the rest
image1.save("output.pdf", save_all=True, append_images=image_list)

print("✅ PDF created successfully: output.pdf")
