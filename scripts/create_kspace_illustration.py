"""Generate a teaching-only Fourier illustration from an analytic synthetic phantom."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N = 256
y, x = np.mgrid[-1:1:complex(N), -1:1:complex(N)]
phantom = np.zeros((N, N))
# Idealized ellipses only; these are not anatomical measurements.
for a, b, x0, y0, angle, value in [
    (.73, .90, 0, 0, 0, .30),
    (.66, .82, 0, 0, 0, .42),
    (.20, .40, -.24, .01, -18, -.35),
    (.20, .40, .24, .01, 18, -.35),
    (.13, .11, 0, -.40, 0, .18),
    (.09, .12, 0, .39, 0, -.20),
]:
    t = np.deg2rad(angle)
    u = (x-x0)*np.cos(t)+(y-y0)*np.sin(t)
    v = -(x-x0)*np.sin(t)+(y-y0)*np.cos(t)
    phantom[(u/a)**2 + (v/b)**2 <= 1] += value
phantom = np.clip(phantom, 0, None)
k = np.fft.fftshift(np.fft.fft2(phantom))
iy, ix = np.mgrid[-N//2:N//2, -N//2:N//2]
central = ix**2+iy**2 <= 12**2
masks = [np.ones_like(central), central, ~central]
names = ["Full k-space", "Central frequencies only", "Peripheral frequencies only"]
fig, axs = plt.subplots(2, 3, figsize=(7.1, 4.55))
fig.subplots_adjust(left=.095, right=.985, bottom=.08, top=.91, wspace=.11, hspace=.26)
scale = np.log1p(np.abs(k)).max()
for j, mask in enumerate(masks):
    s = k*mask
    recon = np.abs(np.fft.ifft2(np.fft.ifftshift(s)))
    if j == 0:
        assert np.allclose(recon, phantom)
    axs[0,j].imshow(np.log1p(np.abs(s)), cmap="gray", interpolation="none", vmin=0, vmax=scale)
    axs[0,j].set_title(names[j], fontsize=10, pad=5)
    axs[1,j].imshow(recon, cmap="gray", interpolation="none", vmin=0, vmax=phantom.max() if j < 2 else recon.max())
    axs[1,j].set_title(["Full reconstruction","Low-pass reconstruction","High-pass magnitude*"][j], fontsize=9, pad=5)
    for ax in axs[:,j]:
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values(): spine.set_visible(False)
fig.text(.032,.72,"k-space\nlog magnitude", rotation=90, ha="center", va="center", fontsize=9)
fig.text(.032,.30,"Inverse FFT\nmagnitude", rotation=90, ha="center", va="center", fontsize=9)
fig.text(.50,.022,"*High-pass panel independently scaled to reveal edges.", fontsize=8, ha="center")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parents[1] / "images")
out = parser.parse_args().output_dir
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out/"kspace_fourier_illustration.pdf", dpi=300)
fig.savefig(out/"kspace_fourier_illustration.png", dpi=160)
