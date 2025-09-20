import os
import requests
from urllib.parse import urlparse

def main():
    # Prompt user for image URL
    image_url = input("Enter the image URL: ").strip()
    
    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)
    
    try:
        # Fetch the image
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors
        
        # Extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # If URL does not contain a filename
            filename = "image_from_web.jpg"
        
        save_path = os.path.join(save_dir, filename)
        
        # Save image in binary mode
        with open(save_path, "wb") as f:
            f.write(response.content)
        
        print(f"Image saved successfully to '{save_path}'")
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching image: {e}")

if __name__ == "__main__":
    main()
