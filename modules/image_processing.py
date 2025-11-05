import numpy as np

def rgb_to_gray(image):
    R, G, B = image[:,:,0], image[:,:,1], image[:,:,2]
    gray = (0.299*R + 0.587*G + 0.114*B).astype(np.uint8)
    return gray

def adjust_brightness(image, factor):
    return np.clip(image * factor, 0, 255).astype(np.uint8)
