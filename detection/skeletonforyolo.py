import os
from ultralytics import YOLO


def main():
    base_path = "."  # Set to your dataset root directory
    train_path = os.path.join(base_path, "train")
    val_path = os.path.join(base_path, "val")
    output_path = os.path.join(base_path, "output")
    detected_images_path = os.path.join(output_path, "detected_images")
    performance_reports_path = os.path.join(output_path, "performance_reports")

    # Create output directories if they don't exist
    os.makedirs(detected_images_path, exist_ok=True)
    os.makedirs(performance_reports_path, exist_ok=True)

    # Load the YOLOv8 model
    model = YOLO("yolov8n.pt")  # You can choose a different model if needed

    try:
        # Train the model
        results = model.train(
            data=os.path.join(base_path, "source.yaml"),
            epochs=64,    # Adjust the number of epochs as needed
            imgsz=640,    # Image size
            batch=8,      # Batch size
            device="0",   # Use GPU (0 for the first GPU)
            save_dir=output_path,
        )

        # Evaluate the model
        metrics = model.val()

        # Save performance reports
        with open(os.path.join(performance_reports_path, "performance_report.txt"), "w") as f:
            f.write(str(metrics))

        # Detect images and save them
        model.predict(
            source=val_path,
            save=True,
            save_dir=detected_images_path,
        )

        print("Training complete. Detected images and performance reports saved.")
    except Exception as e:
        print(f"Error during training/evaluation: {e}")


if __name__ == "__main__":
    main()
