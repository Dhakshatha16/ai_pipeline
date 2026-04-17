# AI Pipeline

A simple AI image classification pipeline for detecting whether images are AI-generated or real.

## Project Overview

This project ingests images, stores metadata, performs feature extraction, and runs inference using a basic PyTorch model.

## Repository Structure

- `main.py` - Main script that processes images from the dataset.
- `ingestion.py` - Copies images into `raw_images/` and inserts records into the database.
- `metadata_extraction.py` - Extracts and stores metadata for ingested images.
- `feature_engineering.py` - Prepares image features for inference.
- `inference_service.py` - Loads the model and predicts whether an image is AI-generated.
- `create_model.py` - Creates and saves a sample model to `model/model.pth`.
- `database.py` - Database connection helper.
- `test_db.py` - Database test script.
- `dataset/` - Input image folders (`AI-Generated Images/`, `Real Images/`).
- `raw_images/` - Local copy of ingested images.
- `model/` - Saved model weights.

## Requirements

- Python 3.8+
- `torch`
- `mysql-connector-python`

## Setup

1. Install dependencies:

```bash
pip install torch mysql-connector-python
```

2. Create the database and tables in MySQL, for example:

```sql
CREATE DATABASE detect_ai;
USE detect_ai;

CREATE TABLE images (
  id INT AUTO_INCREMENT PRIMARY KEY,
  file_path VARCHAR(255),
  status VARCHAR(50)
);

CREATE TABLE predictions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  image_id INT,
  prediction VARCHAR(100),
  confidence FLOAT,
  FOREIGN KEY (image_id) REFERENCES images(id)
);
```

3. Update `database.py` if your MySQL credentials differ.

4. Add image files to `dataset/AI-Generated Images/` and `dataset/Real Images/`.

## Usage

1. Generate the model weights:

```bash
python create_model.py
```

2. Run the pipeline:

```bash
python main.py
```

3. Review results and database records.

## Notes

- `main.py` processes both AI-generated and real images from the `dataset/` folders.
- `ingestion.py` copies source images into `raw_images/` and saves their metadata.
- `inference_service.py` makes predictions and logs them in the database.

## License

This project is provided as-is.
