"""Image-text similarity classification using Hugging Face CLIP."""
import csv
from pathlib import Path
from typing import Iterable

import torch
from PIL import Image, UnidentifiedImageError
from transformers import CLIPModel, CLIPProcessor


def parse_labels(raw_labels: str) -> list[str]:
    """Split comma-separated labels, remove whitespace and duplicates."""
    if not isinstance(raw_labels, str):
        return []
    labels = []
    seen = set()
    for item in raw_labels.split(","):
        label = item.strip()
        if label and label.casefold() not in seen:
            labels.append(label)
            seen.add(label.casefold())
    return labels


class ImageTextClassifier:
    """Compare an image with candidate text labels using a CLIP model."""

    def __init__(self, model_id: str = "openai/clip-vit-base-patch32"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.processor = CLIPProcessor.from_pretrained(model_id)
        self.model = CLIPModel.from_pretrained(model_id).to(self.device)
        self.model.eval()

    def classify(self, image_path: str | Path, labels: Iterable[str]) -> list[tuple[str, float]]:
        labels = list(labels)
        if not labels:
            raise ValueError("비교할 후보 항목이 없습니다.")

        try:
            with Image.open(image_path) as source:
                image = source.convert("RGB")
        except (UnidentifiedImageError, OSError) as exc:
            raise ValueError(f"이미지를 열 수 없습니다: {image_path}") from exc

        inputs = self.processor(
            text=labels,
            images=image,
            return_tensors="pt",
            padding=True,
        )
        inputs = {key: value.to(self.device) for key, value in inputs.items()}

        with torch.inference_mode():
            outputs = self.model(**inputs)
            probabilities = outputs.logits_per_image.softmax(dim=1)[0]

        scores = probabilities.detach().cpu().tolist()
        return sorted(zip(labels, scores), key=lambda item: item[1], reverse=True)


def save_results(results: Iterable[tuple[str, float]], output_path: str | Path) -> None:
    """Save label-score pairs to a UTF-8 CSV file."""
    with open(output_path, "w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["label", "similarity_score"])
        writer.writerows((label, f"{score:.6f}") for label, score in results)
