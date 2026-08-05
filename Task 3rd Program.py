import os
import shutil

def organize_png_images():
    
    source_folder = '/storage/emulated/0/Documents/source_images'
    output_folder = '/storage/emulated/0/Documents/destination_images'
    
    if not os.path.exists(source_folder):
        print(f"Error: '{source_folder}'This  folder not defined!")
        return

    # Destination folder 
    os.makedirs(output_folder, exist_ok=True)
    
    # jest .png images 
    images = [f for f in os.listdir(source_folder) if f.lower().endswith('.png')]
    
    if not images:
        print("No PNG images found in the source folder.")
        return

    print(f"Total {len(images)} PNG images found. Organizing...")

    
    for img_name in images:
        src_path = os.path.join(source_folder, img_name)
        
        category_folder = os.path.join(output_folder, 'png_collection')
        os.makedirs(category_folder, exist_ok=True)
        
        dest_path = os.path.join(category_folder, img_name)
        
        shutil.copy(src_path, dest_path)
        print(f"Copied: {img_name} -> {category_folder}")

    print("\nPNG Image Organization Completed Successfully!")

if __name__ == "__main__":
    organize_png_images()
