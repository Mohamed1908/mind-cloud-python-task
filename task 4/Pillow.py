from PIL import Image

def modify_image(input_path, output_path):
    # Open the image file
    with Image.open(input_path) as img:
        # Convert to RGB if not already (handles PNG transparency, etc.)
        img = img.convert('RGB')
        
        # Get image dimensions
        width, height = img.size
        
        # Calculate the left quarter width
        left_quarter = width // 4
        
        # Create a black rectangle for the left quarter
        for x in range(left_quarter):
            for y in range(height):
                img.putpixel((x, y), (0, 0, 0))  # Set pixel to black (R=0, G=0, B=0)
        
        # Save the modified image
        img.save(output_path)
        print(f"Modified image saved to {output_path}")

# Example usage
input_image_path = r"C:\Users\KimoStore\Downloads\meme.jpg"
output_image_path = r"C:\Users\KimoStore\Downloads\meme2.jpg"  # Replace with your desired output path

modify_image(input_image_path, output_image_path)