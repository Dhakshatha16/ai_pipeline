import os
from ingestion import ingest_image
from metadata_extraction import extract_metadata
from inference_service import run_inference

base_path = "dataset"

folders = ["AI-Generated Images", "Real Images"]

for folder in folders:
    folder_path = os.path.join(base_path, folder)

    for filename in os.listdir(folder_path):
        image_path = os.path.join(folder_path, filename)

        print("\nProcessing:", image_path)

        image_id, new_path = ingest_image(image_path)
        extract_metadata(image_id, new_path)
        prediction, confidence = run_inference(image_id, new_path)

        print("Prediction:", prediction)
        print("Confidence:", confidence)
