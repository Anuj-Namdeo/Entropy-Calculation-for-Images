from pathlib import Path
from typing import Dict, Tuple

import numpy as np
from PIL import Image
import matplotlib.pyplot as plt


def load_image(image_path: str) -> np.ndarray:
    """
    Load an image and convert it to RGB.
    Returns: NumPy array of shape (H, W, 3)
    """
    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    with Image.open(path) as image:
        image = image.convert("RGB")
        image_array = np.asarray(image)

    return image_array


def compute_power_spectrum(channel: np.ndarray) -> np.ndarray:
    """
    Compute the 2D FFT and power spectrum.
    E(u,v) = |F(u,v)|^2
    """
    fft_result = np.fft.fft2(channel)
    power_spectrum = np.abs(fft_result) ** 2
    return power_spectrum


def compute_spectral_entropy(power_spectrum: np.ndarray) -> float:
    """
    Calculate normalized Shannon spectral entropy.
    """
    energy = power_spectrum.ravel()
    energy = energy[energy > 0]

    if len(energy) == 0:
        raise ValueError("Power spectrum contains no positive values.")

    probabilities = energy / np.sum(energy)
    entropy = -np.sum(probabilities * np.log2(probabilities))

    n = len(probabilities)
    return float(entropy / np.log2(n)) if n > 1 else 0.0


def compute_radial_profile(power_spectrum: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    Computes 1D radially averaged power spectrum from a 2D power spectrum.
    """
    H, W = power_spectrum.shape
    cy, cx = H / 2, W / 2

    y, x = np.ogrid[:H, :W]
    r = np.round(np.sqrt((x - cx) ** 2 + (y - cy) ** 2)).astype(int)

    E_shifted = np.fft.fftshift(power_spectrum)

    r_flat = r.ravel()
    E_shifted_flat = E_shifted.ravel()

    r_bincount = np.bincount(r_flat)
    energy_bincount = np.bincount(r_flat, weights=E_shifted_flat)

    valid = r_bincount > 0
    radial_mean = energy_bincount[valid] / r_bincount[valid]
    r_valid = np.arange(len(r_bincount))[valid]

    return r_valid, radial_mean


def save_radial_plot_and_get_slope(
    power_r: np.ndarray,
    power_g: np.ndarray,
    power_b: np.ndarray,
    image_name: str,
    output_dir: Path,
) -> float:
    """
    Computes 1D radially averaged spectra, calculates the slope of the Mean RGB
    spectrum on a log-log scale, and saves the plot.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    save_path = output_dir / f"{Path(image_name).stem}_spectrum.png"

    # Compute radial profiles
    r_valid, mean_r = compute_radial_profile(power_r)
    _, mean_g = compute_radial_profile(power_g)
    _, mean_b = compute_radial_profile(power_b)

    # Mean RGB spectrum
    mean_rgb = (mean_r + mean_g + mean_b) / 3.0

    # Filter out r=0 and non-positive energy for log-log fit
    mask = (r_valid > 0) & (mean_rgb > 0)
    r_fit = r_valid[mask]
    rgb_fit = mean_rgb[mask]

    log_r = np.log10(r_fit)
    log_rgb = np.log10(rgb_fit)

    # Linear regression in log10-log10 space: log10(E) = slope * log10(r) + intercept
    slope, intercept = np.polyfit(log_r, log_rgb, deg=1)
    fitted_line = 10 ** (intercept + slope * log_r)

    # Visualization
    plt.figure(figsize=(10, 6))
    plt.plot(r_fit, mean_r[mask], color="red", alpha=0.5, label="Red Channel")
    plt.plot(r_fit, mean_g[mask], color="green", alpha=0.5, label="Green Channel")
    plt.plot(r_fit, mean_b[mask], color="blue", alpha=0.5, label="Blue Channel")
    plt.plot(r_fit, rgb_fit, color="black", linewidth=2, label="Mean RGB")
    plt.plot(
        r_fit,
        fitted_line,
        color="darkorange",
        linestyle="--",
        linewidth=2,
        label=f"Fit Slope (m = {slope:.2f})",
    )

    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Spatial Frequency (r)")
    plt.ylabel("Power Spectrum E(r)")
    plt.title(f"Radially Averaged Spectrum: {image_name}\nMean RGB Slope: {slope:.3f}")
    plt.legend()
    plt.grid(True, which="both", ls="--", alpha=0.5)

    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()

    return float(slope)


def analyze_image(image_path: str) -> Dict[str, float]:
    """
    Calculate spectral entropy, mean RGB spectrum slope, and save plot.
    """
    image = load_image(image_path)

    # Extract RGB channels
    red = image[:, :, 0]
    green = image[:, :, 1]
    blue = image[:, :, 2]

    # Calculate 2D power spectra
    red_power = compute_power_spectrum(red)
    green_power = compute_power_spectrum(green)
    blue_power = compute_power_spectrum(blue)

    # Calculate spectral entropies
    entropy_red = compute_spectral_entropy(red_power)
    entropy_green = compute_spectral_entropy(green_power)
    entropy_blue = compute_spectral_entropy(blue_power)
    entropy_mean = np.mean([entropy_red, entropy_green, entropy_blue])

    # Save plot and compute slope of the Mean RGB curve
    plot_dir = Path("results/plots")
    slope = save_radial_plot_and_get_slope(
        red_power,
        green_power,
        blue_power,
        Path(image_path).name,
        plot_dir,
    )

    return {
        "entropy_R": entropy_red,
        "entropy_G": entropy_green,
        "entropy_B": entropy_blue,
        "entropy_RGB_mean": float(entropy_mean),
        "spectral_slope": slope,
    }