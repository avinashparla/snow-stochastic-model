![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Research-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
# 🌨️ Stochastic Snow Modeling

**Comparative Stochastic Modeling of Snow Surface Evolution Using Volatility and Risk-Based Metrics**

---

## 📌 Overview

This project develops a **stochastic framework for modeling snow surface evolution** using:

- 🌍 ERA5-Land atmospheric data  
- 🏔️ Copernicus DEM terrain data  
- 📊 Risk-based and variability metrics  

We compare four model classes:

- Deterministic model  
- Stochastic diffusion  
- Stochastic volatility  
- Jump-diffusion  

---

## 🧠 Key Idea

Traditional snow models capture **mean behavior** but fail to represent:

- Variability  
- Turbulence-driven redistribution  
- Extreme events  

👉 This work introduces **stochastic processes** to model these effects.

---

## ⚙️ Models Implemented

| Model | Description |
|------|------------|
| Deterministic | Baseline physics-driven model |
| Diffusion | Adds random noise |
| Stochastic Volatility | Wind-driven variability |
| Jump Diffusion | Extreme event modeling |

---

## 📊 Metrics Used

- Variability (σ)
- Instability Index
- Value at Risk (VaR)
- Expected Shortfall (ES)
- Entropy

---

## 📊 Validation

The model is validated against key physical drivers:

* **Wind Variability vs Instability**
* **Terrain Slope vs Instability**
* **Correlation Analysis**

Validation notebook:
`notebooks/05_validation.ipynb`

Key results:

* Strong positive correlation with wind variability (~0.87)
* Moderate negative correlation with slope (~-0.56)

These results confirm the physical consistency of the stochastic modeling framework.


## 📁 Repository Structure

notebooks/ → Full workflow
latex/ → Paper source
figures/ → Generated figures
processed/ → Model outputs (small subset)


---

## ▶️ How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run notebooks in order:

- `01_merge_and_explore.ipynb`  
- `02_modeling.ipynb`  
- `03_metrics.ipynb`  
- `04_figures.ipynb`
- `05_validation.ipynb`

---

## 📂 Data

- ERA5-Land: https://cds.climate.copernicus.eu/  
- Copernicus DEM (GLO-30)

⚠️ Raw data not included due to size constraints.  
Scripts are provided for full reproducibility.

---

## 📄 Paper

Preprint coming soon (arXiv)

---

## 👨‍💻 Author

**Avinash Parla**

---

## 📜 License

MIT License
