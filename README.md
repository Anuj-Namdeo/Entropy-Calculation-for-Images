# Image Spectral Entropy Analysis Using Python

### Frequency-Domain Image Analysis Using 2D Fourier Transform and Shannon Entropy

**Author:** Anuj Namdeo  
**GitHub:** [Anuj-Namdeo](https://github.com/Anuj-Namdeo)

---

## Overview

This project implements an image-processing and information-analysis pipeline to study the distribution of spatial-frequency information in digital images.

The analysis uses the **Two-Dimensional Fast Fourier Transform (2D FFT)** to transform image channels from the spatial domain into the frequency domain.

The resulting power spectrum is used to calculate normalised Shannon spectral entropy for individual RGB channels. Radially averaged power spectra and log-log spectral slopes are also analysed to understand the frequency characteristics of the images.

The project demonstrates the practical application of digital signal processing, Fourier analysis, information theory, and Python-based numerical computation.

## Objectives

- Load and process digital images.
- Convert images into RGB colour channels.
- Apply 2D Fast Fourier Transform to each channel.
- Calculate power spectral density.
- Compute normalised Shannon spectral entropy.
- Analyse frequency-domain energy distribution.
- Generate radially averaged power spectra.
- Estimate spectral slopes using log-log analysis.
- Export numerical results into CSV format.
- Generate visual plots for spectral analysis.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core implementation |
| NumPy | FFT and numerical computation |
| Pillow (PIL) | Image loading and processing |
| Matplotlib | Spectral visualisation |
| Pandas | Data handling and CSV export |
| pathlib | File and directory management |

## Methodology

### 1. Image Acquisition

Images are loaded from category-specific directories and converted into RGB format.

### 2. RGB Channel Separation

Each image is separated into:

- Red channel
- Green channel
- Blue channel

### 3. Two-Dimensional Fourier Transform

The 2D FFT converts each image channel from spatial representation into frequency-domain representation.

### 4. Power Spectrum Calculation

The power spectrum is calculated using:

\[
P(u,v)=|F(u,v)|^2
\]

Where:

- \(F(u,v)\) represents the Fourier transform.
- \(P(u,v)\) represents the frequency-domain power spectrum.

### 5. Shannon Spectral Entropy

The power-spectrum values are normalised into a probability distribution:

\[
p_i=\frac{P_i}{\sum_j P_j}
\]

Shannon entropy is then calculated as:

\[
H=-\sum_i p_i\log_2(p_i)
\]

The normalised entropy is:

\[
H_{norm}=\frac{H}{\log_2(N)}
\]

Where N is the number of positive power-spectrum entries used in the calculation.

The entropy value describes how distributed the frequency-domain energy is.

### 6. Radial Power Spectrum

The frequency-domain spectrum is shifted so that the zero-frequency component is centred.

Frequency components are grouped according to their radial distance from the centre, allowing the average power at different spatial frequencies to be analysed.

### 7. Spectral Slope Estimation

A linear fit is performed in log-log coordinates:

\[
\log_{10}(P(r))=m\log_{10}(r)+c
\]

Where:

- \(m\) represents the estimated spectral slope.
- \(r\) represents radial frequency.
- \(P(r)\) represents radially averaged power.

## Processing Workflow

```text
        Input Images
              |
              v
       Image Loading
              |
              v
        RGB Conversion
              |
              v
      RGB Channel Separation
        /      |      \
       R       G       B
       |       |       |
       v       v       v
      2D FFT for Each Channel
              |
              v
        Power Spectrum
              |
              v
      Shannon Entropy
              |
              v
      Normalised Entropy
              |
              v
     Radial Spectrum Analysis
              |
              v
       Spectral Slope
              |
              v
       CSV + Visual Plots
```

## Output Parameters

The analysis generates the following measurements:

| Parameter | Description |
|---|---|
| Entropy_R | Normalised spectral entropy of the red channel |
| Entropy_G | Normalised spectral entropy of the green channel |
| Entropy_B | Normalised spectral entropy of the blue channel |
| Entropy_RGB_Mean | Average RGB spectral entropy |
| Spectral_Slope | Estimated slope of the mean RGB radial power spectrum |

## Repository Structure

```text
Entropy-Calculation-for-Images/
│
├── data/
│   └── images/
│
├── results/
│   ├── spectral_entropy_results.csv
│   └── plots/
│
├── src/
│   └── spectral_analysis.py
│
├── run_analysis.py
│
└── README.md
```

## Installation and Execution

### Prerequisites

- Python 3.x
- pip package manager

### Step 1: Clone the Repository

```bash
git clone https://github.com/Anuj-Namdeo/Entropy-Calculation-for-Images.git
```

### Step 2: Navigate to the Project

```bash
cd Entropy-Calculation-for-Images
```

### Step 3: Install Dependencies

```bash
pip install numpy pandas pillow matplotlib
```

### Step 4: Prepare Input Images

Place images inside category-specific folders under:

```text
data/images/
```

### Step 5: Execute the Analysis

```bash
python run_analysis.py
```

The script processes supported images and generates CSV measurements and spectral visualisations in the results directory.

## Applications

The techniques implemented in this project can support:

- Digital image processing.
- Frequency-domain image analysis.
- Image texture and information analysis.
- Comparative image studies.
- Image compression research.
- Image degradation analysis.
- Experimental image-quality research.

## Future Improvements

- Compare spectral entropy across different image categories.
- Analyse grayscale and alternative colour spaces.
- Investigate the impact of image compression.
- Compare original and degraded images.
- Develop an interactive spectral-analysis dashboard.
- Extend the pipeline to larger image datasets.
- Explore entropy-based image-quality indicators.

## Limitations

Spectral entropy describes the distribution of frequency-domain energy. It is not, by itself, a complete measure of image quality, sharpness, or visual complexity.

Results depend on image content, resolution, preprocessing, and analysis settings. Comparisons should therefore use consistent processing conditions.

## Skills Demonstrated

- Digital Signal Processing
- Two-Dimensional Fourier Transform
- Information Theory
- Shannon Entropy
- Frequency-Domain Analysis
- Python Programming
- Numerical Computation
- Data Visualisation
- Automated Image Processing

---

**Developed by Anuj Namdeo**  
[GitHub Profile](https://github.com/Anuj-Namdeo)
