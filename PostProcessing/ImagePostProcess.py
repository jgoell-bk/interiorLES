
#SCRIPT FOR POST PROCESSING. 

import sys


import numpy as np

import matplotlib.pyplot as plt
plt.rcParams['mathtext.fontset'] = 'stix'
plt.rcParams['font.family'] = 'STIXGeneral'
plt.rcParams['lines.linewidth'] = 1
plt.rcParams['xtick.labelsize'] = 16
plt.rcParams['ytick.labelsize'] = 16
plt.rcParams['axes.labelsize'] = 18
plt.rcParams['legend.fontsize'] = 20
plt.rcParams['axes.titlesize'] = 20
# %matplotlib inline

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import weibull_min, probplot
import scipy as sp

def crop_image(image, trim_lr=400):
    """
    Crop `trim_lr` pixels from both the left and right sides of an image.

    Parameters
    ----------
    image : np.ndarray
        Image array of shape (H, W) or (H, W, C).
    trim_lr : int
        Pixels to remove from left and right.

    Returns
    -------
    np.ndarray
        Cropped image.
    """
    h, w = image.shape[:2]
    if 2 * trim_lr >= w:
        raise ValueError(f"trim_lr={trim_lr} is too large for image width {w}.")
    return image[:, trim_lr:w-trim_lr, ...]

def crop_image_corner(image, trim_top=170, trim_bottom=170, trim_left=60, trim_right=60):
    """
    Corner-case crop:
      - removes top/bottom whitespace aggressively
      - keeps a small margin on left/right
    """
    h, w = image.shape[:2]
    y0 = max(0, trim_top)
    y1 = max(y0 + 1, h - trim_bottom)
    x0 = max(0, trim_left)
    x1 = max(x0 + 1, w - trim_right)
    return image[y0:y1, x0:x1, ...]


def collapse_grey_scale(image):
    grey = np.mean(image[..., :3], axis=-1).astype(float)
    mask = (image[...,0] == image[...,1]) & (image[...,0] == image[...,2])  # True where R=G=B
    grey[~mask] = np.nan
    return grey

def index_in_array(array, value):
    return np.where(array == value)[0][0]

def get_image_slice(theta, z):
  return np.s_[:, :, index_in_array(image_zs, z), index_in_array(thetas, theta)]


from mpl_toolkits.axes_grid1 import make_axes_locatable
pixels = 300

## ALL 330 DEG.
# GO z2, z4, z8 for Umag and STD then y-5, y0, y5

#All lowest lengths
path_imageA = "/oak/stanford/groups/gorle/jgoell/interiorLES/through/IMAGES/Test5/TOP_AVG_UMAG_Z_1p5.01000000.png" #180 deg
path_imageB = "/oak/stanford/groups/gorle/jgoell/interiorLES/dual/IMAGES/Test5/TOP_AVG_UMAG_Z_1p5.01000000.png" #180 deg
path_imageC = "/oak/stanford/groups/gorle/jgoell/interiorLES/corner/IMAGES/Test6/TOP_AVG_UMAG_Z_1p5.00300000.png"
path_imageD = "/oak/stanford/groups/gorle/jgoell/interiorLES/corner/IMAGES/TOP_AVG_UMAG_Z_1p5.01200000.png"

U_avg_scale = 15.3
#U_rms_scale = 6.0

# --- HELPERS ---
def load_gray(path,theta):
    img = plt.imread(path)
    # Convert RGBA/RGB -> grayscale if needed
    if img.ndim == 3:
        #img = sp.ndimage.rotate(img, 90-theta, reshape=False)
        img = crop_image(img, trim_lr=400)
        img = collapse_grey_scale(img)

    return img

def load_gray_corner(path,theta):
    img = plt.imread(path)
    # Convert RGBA/RGB -> grayscale if needed
    if img.ndim == 3:
        #img = sp.ndimage.rotate(img, 90-theta, reshape=False
        if "corner" in path.lower():
           img = crop_image_corner(img, trim_top=250, trim_bottom=250, trim_left=650, trim_right=650)
        else:
            img = crop_image(img, trim_lr=100)
        img = collapse_grey_scale(img)

    return img

imageA = load_gray(path_imageA, 0) * U_avg_scale
imageB = load_gray(path_imageB, 0) * U_avg_scale
imageC = load_gray_corner(path_imageC, 0) * U_avg_scale
imageD = load_gray_corner(path_imageD, 0) * U_avg_scale


# ----- organize panels -----
panels = [
    (imageA,  "Cross - Top View (Z=1.5m) - Uavg", U_avg_scale, "m/s"),
    (imageB,  "Dual - Top View (Z=1.5m) - Uavg", U_avg_scale, "m/s"),
     (imageC, "Corner - Top View (Z=1.5m) - Uavg", U_avg_scale, "m/s"),
    (imageD, "Corner - Top View (Z=1.5m) - Uavg", U_avg_scale, "m/s")
]
# ----- choose color limits -----
# For comparability:
#   - both Uavg panels share the same vmin/vmax (0..u_avg_scale)
#   - both Urms panels share the same vmin/vmax (0..u_rms_scale)
vlims = {
    "Uavg": (0.0, 6),
    "Urms": (0.0, 10),
}

# ----- plot -----
fig, axes = plt.subplots(2, 2, figsize=(12, 10),)
# constrained_layout=False

for ax, (data, title, scale, unit) in zip(axes.ravel(), panels):
    field_type = "Uavg" if "Uavg" in title else "Urms"
    vmin, vmax = vlims[field_type]
    cmap = plt.cm.magma
    cmap.set_bad(color="grey")  # pick any background (light blue/grey/white)
    im = ax.imshow(data, cmap=cmap, vmin=vmin, vmax=vmax, origin="upper")
    ax.set_title(title)
    ax.axis("off")

    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="4.5%", pad=0)
    cb = plt.colorbar(im, cax=cax)
    cb.set_label(unit)
plt.tight_layout()
plt.savefig('TestPic1.png', dpi=300, bbox_inches='tight')


