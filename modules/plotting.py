import matplotlib.pyplot as plt

def plot_images(images, titles, save_path=None):
    fig, axes = plt.subplots(1, len(images), figsize=(15,5))
    for i, ax in enumerate(axes):
        ax.imshow(images[i], cmap='gray')
        ax.set_title(titles[i], fontsize=10, fontweight='bold')
        ax.axis('off')
    if save_path:
        plt.savefig(save_path)
    plt.show()

def plot_histograms(images, titles, colors):
    fig, axes = plt.subplots(1, len(images), figsize=(15,5))
    for i, ax in enumerate(axes):
        ax.hist(images[i].ravel(), bins=255, range=(0,255), color=colors[i])
        ax.set_title(f"{titles[i]} Histogram", fontsize=10, fontweight='bold')
        ax.set_xlim(0,255)
  