import cv2
import matplotlib.pyplot as plt
import numpy as np
import re


def extract_number(path):
    numbers = re.findall(r"\d+", path.name)
    return int(numbers[0]) if numbers else -1

def load_image_and_mask(dataset_path, class_name, index):
    class_path = dataset_path / class_name

    images = sorted(
        [
            path for path in class_path.glob("*.png")
            if "_mask" not in path.name
        ],
        key=extract_number
    )

    image_path = images[index]
    mask_path = image_path.with_name(image_path.stem + "_mask.png")

    image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
    mask = cv2.imread(str(mask_path), cv2.IMREAD_GRAYSCALE)

    return image, mask, image_path, mask_path

def preprocess_image(image):
    resized_image = cv2.resize(image, (256, 256))
    denoised_image = cv2.medianBlur(resized_image, 3)

    clahe = cv2.createCLAHE(clipLimit=1.0, tileGridSize=(8, 8))
    clahe_image = clahe.apply(denoised_image)

    normalized_image = clahe_image / 255.0

    return resized_image, denoised_image, clahe_image, normalized_image


def preprocess_mask(mask):
    resized_mask = cv2.resize(mask, (256, 256), interpolation=cv2.INTER_NEAREST)
    binary_mask = resized_mask > 127

    return binary_mask


def show_preprocessing_result(image, normalized_image, processed_mask):
    plt.figure(figsize=(12, 4))

    plt.subplot(1, 3, 1)
    plt.imshow(image, cmap="gray")
    plt.title("Imagen original")
    plt.axis("off")

    plt.subplot(1, 3, 2)
    plt.imshow(normalized_image, cmap="gray")
    plt.title("Imagen preprocesada")
    plt.axis("off")

    plt.subplot(1, 3, 3)
    plt.imshow(normalized_image, cmap="gray")

    # Crear una capa roja transparente solo donde la máscara es True
    red_overlay = np.zeros((processed_mask.shape[0], processed_mask.shape[1], 4))
    red_overlay[processed_mask] = [1, 0, 0, 0.4]

    plt.imshow(red_overlay)
    plt.title("Máscara superpuesta")
    plt.axis("off")

    plt.show()