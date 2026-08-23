"""
Trains the skin-condition image classifier via transfer learning on
EfficientNet-B0. Requires a real dataset arranged as:

data/skin_dataset/
    train/<class_name>/*.jpg
    val/<class_name>/*.jpg

Good public sources: HAM10000 (Kaggle/ISIC), DermNet, ISIC Archive.
This exact script pattern (swap the dataset path) also works for the
eye-disease model (APTOS) and chest X-ray model (Kaggle Pneumonia/ChestX-ray14).
"""
import json
import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms, models

DATA_DIR = "data/skin_dataset"
MODEL_DIR = "models"
EPOCHS = 10
BATCH_SIZE = 32
LR = 1e-4


def main():
    train_dir = os.path.join(DATA_DIR, "train")
    val_dir = os.path.join(DATA_DIR, "val")
    if not os.path.exists(train_dir) or not os.path.exists(val_dir):
        raise FileNotFoundError(
            f"Expected {train_dir} and {val_dir} to exist. Download a dataset "
            "(e.g. HAM10000) and arrange it into class subfolders first."
        )

    os.makedirs(MODEL_DIR, exist_ok=True)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    train_transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    val_transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])

    train_ds = datasets.ImageFolder(train_dir, transform=train_transform)
    val_ds = datasets.ImageFolder(val_dir, transform=val_transform)

    train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=BATCH_SIZE)

    num_classes = len(train_ds.classes)
    print("Classes:", train_ds.classes)

    model = models.efficientnet_b0(weights=models.EfficientNet_B0_Weights.DEFAULT)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, num_classes)
    model = model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=LR)

    for epoch in range(EPOCHS):
        model.train()
        total_loss = 0.0
        for imgs, labels in train_loader:
            imgs, labels = imgs.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(imgs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()

        model.eval()
        correct, total = 0, 0
        with torch.no_grad():
            for imgs, labels in val_loader:
                imgs, labels = imgs.to(device), labels.to(device)
                outputs = model(imgs)
                _, preds = torch.max(outputs, 1)
                correct += (preds == labels).sum().item()
                total += labels.size(0)

        print(f"Epoch {epoch+1}/{EPOCHS} | Loss: {total_loss/len(train_loader):.4f} | Val Acc: {correct/total:.4f}")

    torch.save(model.state_dict(), os.path.join(MODEL_DIR, "skin_model.pth"))
    with open(os.path.join(MODEL_DIR, "skin_classes.json"), "w") as f:
        json.dump(train_ds.classes, f)

    print(f"Saved model to {MODEL_DIR}/skin_model.pth")


if __name__ == "__main__":
    main()
