from PIL import Image
import os
from database import get_connection

def extract_metadata(image_id, file_path):
    img = Image.open(file_path)

    width, height = img.size
    format_type = img.format
    file_size = os.path.getsize(file_path) / 1024  # KB

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO metadata 
        (image_id, width, height, format, file_size)
        VALUES (%s, %s, %s, %s, %s)
    """, (image_id, width, height, format_type, file_size))

    conn.commit()
    cursor.close()
    conn.close()
