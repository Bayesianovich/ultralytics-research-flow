from ultralytics import YOLO

def main():
    # 1. Load a model
    # Load a pretrained model (recommended for training)
    model = YOLO('yolov8n.pt')  

    # 2. Train the model
    # We use 'coco8.yaml' as a tiny dataset for demonstration purposes.
    # In a real scenario, replace this with your dataset yaml.
    print("Starting training...")
    results = model.train(
        data='coco8.yaml', 
        epochs=3,  # Short run for testing
        imgsz=640,
        project='runs/detect',
        name='demo_experiment'
    )
    
    # 3. Validation
    print("Starting validation...")
    metrics = model.val()
    print(f"mAP50-95: {metrics.box.map}")

    # 4. Success message
    print("Training and validation complete. Check 'runs/' folder for results.")

if __name__ == '__main__':
    main()
