import matplotlib.image as mpimg

def load_image(path):
    image = mpimg.imread(path)
    return image
