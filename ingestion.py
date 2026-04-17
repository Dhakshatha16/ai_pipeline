import shutil
import os
from database import get_connection

def ingest_image(image_path):
    # Create raw_images folder if not exists
    os.makedirs("raw_images", exist_ok=True)

    # Get image filename
    filename = os.path.basename(image_path)

    # New path inside raw_images folder
    new_path = os.path.join("raw_images", filename)

    # Copy image to raw_images
    shutil.copy(image_path, new_path)

    # Connect to database
    conn = get_connection()
    cursor = conn.cursor()

    # Insert record into images table
    cursor.execute(
        "INSERT INTO images (file_path, status) VALUES (%s, %s)",
        (new_path, "received")
    )

    # Commit changes
    conn.commit()

    # Get auto-generated image_id
    image_id = cursor.lastrowid

    # Close connection
    cursor.close()
    conn.close()

    return image_id, new_path
