import cv2
import os

os.makedirs("outputs", exist_ok=True)

width = int(input("Enter image width: "))
brightness = int(input("Enter brightness: "))

for file in os.listdir("inputs"):
    image = cv2.imread("inputs/" + file)

    if image is None:
        continue

    name = input("Enter product name: ")

    height = int(image.shape[0] * width / image.shape[1])
    image = cv2.resize(image, (width, height))

    image = cv2.convertScaleAbs(image, alpha=1, beta=brightness)

    cv2.putText(image, name, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 255, 255), 2)

    image = cv2.copyMakeBorder(image, 15, 15, 15, 15,
                               cv2.BORDER_CONSTANT,
                               value=(255, 0, 0))

    cv2.imwrite("outputs/" + file, image)

print("Images saved successfully!")
