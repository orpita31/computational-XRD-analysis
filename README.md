# Computational XRD Analysis
## Project Overview

This project focuses on theoretical X-ray diffraction (XRD) pattern simulation using Python and the Pymatgen library.

The objective is to simulate powder XRD patterns from crystallographic information files (CIF) and extract important diffraction parameters.

## Current Implementation

- Loading crystal structures from CIF files.
- Simulating theoretical XRD patterns using Pymatgen.
- Extracting 2θ diffraction angles.
- Calculating diffraction peak intensities.
- Extracting Miller indices (hkl).
- Extracting interplanar spacing (d-spacing).
- Exporting peak information into CSV files.
- Visualizing XRD patterns using Matplotlib.

## Technologies Used

- Python
- Pymatgen
- NumPy
- Pandas
- Matplotlib

## Project Structure

```text
computational-xrd-analysis/
├── data/
├── figures/
├── results/
├── src/
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Place your CIF file inside the `data/` directory.

Run:

```bash
python src/xrd_analysis.py
```

## Current Study

The initial simulation uses aluminium (Al) as the crystal structure.

