import matplotlib.pyplot as plt
import numpy as np
from modules.image_loader import load_image
from modules.image_processing import rgb_to_gray, adjust_brightness
from modules.statistics import compute_statistics
from modules.plotting import plot_images, plot_histograms

#بارگذاری تصویر

image = load_image("images/image_1.jpg")

plt.imshow(image)          # نمایش تصویر
plt.axis("off")            # بدون محور
plt.title("Original Image")
plt.show()

#تبدیل به خاکستری و ساخت نسخه روشن/تیره
gray = rgb_to_gray(image).astype(np.uint8)
brighter = adjust_brightness(gray, 1.4).astype(np.uint8)
darker = adjust_brightness(gray, 0.04).astype(np.uint8)

images = [gray, brighter, darker]
titles = ["Grayscale", "Brighter", "Darker"]
colors = ["black", "darkblue", "darkred"]

#محاسبه آمارها
for i, img in enumerate(images):
    mean_val, var_val, min_val, max_val = compute_statistics(img)
    print(f"{titles[i]} Image:")
    print(f"Mean: {mean_val:.2f}\nVariance: {var_val:.2f}\nMin: {min_val}\nMax: {max_val}")
    print("-"*40)

#رسم تصاویر و هیستوگرام‌ها
plot_images(images, titles)
plot_histograms(images, titles, colors)
