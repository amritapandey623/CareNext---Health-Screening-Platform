import os
import random
import shutil
import pandas as pd

# CHANGE THIS PATH if your archive is somewhere else
SOURCE_DIR = r"C:\Users\kinga\Downloads\archive"

OUTPUT_DIR = "data/skin_dataset"

TRAIN_RATIO = 0.8
RANDOM_SEED = 42

random.seed(RANDOM_SEED)


def main():

    metadata_file = os.path.join(
        SOURCE_DIR,
        "HAM10000_metadata.csv"
    )

    image_dirs = [
        os.path.join(SOURCE_DIR, "HAM10000_images_part_1"),
        os.path.join(SOURCE_DIR, "HAM10000_images_part_2")
    ]

    # Check metadata
    if not os.path.exists(metadata_file):
        raise FileNotFoundError(
            f"Metadata file not found:\n{metadata_file}"
        )

    # Read metadata
    df = pd.read_csv(metadata_file)

    print("Total images in metadata:", len(df))
    print("Classes:", sorted(df["dx"].unique()))

    # Create a map:
    # image_id -> actual image path
    image_paths = {}

    print("\nFinding images...")

    for image_dir in image_dirs:

        if not os.path.exists(image_dir):
            print("Warning: folder not found:", image_dir)
            continue

        for filename in os.listdir(image_dir):

            if filename.lower().endswith(".jpg"):

                image_id = os.path.splitext(filename)[0]

                image_paths[image_id] = os.path.join(
                    image_dir,
                    filename
                )

    print("Images found:", len(image_paths))

    # Create output directories
    for split in ["train", "val"]:

        for class_name in sorted(df["dx"].unique()):

            folder = os.path.join(
                OUTPUT_DIR,
                split,
                class_name
            )

            os.makedirs(folder, exist_ok=True)

    # Group images by class
    for class_name, group in df.groupby("dx"):

        records = []

        for _, row in group.iterrows():

            image_id = row["image_id"]

            if image_id in image_paths:
                records.append(
                    (image_id, image_paths[image_id])
                )
            else:
                print("Image not found:", image_id)

        # Shuffle
        random.shuffle(records)

        # 80% train, 20% validation
        split_index = int(len(records) * TRAIN_RATIO)

        train_records = records[:split_index]
        val_records = records[split_index:]

        print(
            f"\nClass: {class_name}"
            f"\nTrain: {len(train_records)}"
            f"\nValidation: {len(val_records)}"
        )

        # Copy training images
        for image_id, source_path in train_records:

            destination = os.path.join(
                OUTPUT_DIR,
                "train",
                class_name,
                image_id + ".jpg"
            )

            shutil.copy2(source_path, destination)

        # Copy validation images
        for image_id, source_path in val_records:

            destination = os.path.join(
                OUTPUT_DIR,
                "val",
                class_name,
                image_id + ".jpg"
            )

            shutil.copy2(source_path, destination)

    print("\n===================================")
    print("Dataset preparation completed!")
    print("===================================")
    print(f"Dataset created at: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()