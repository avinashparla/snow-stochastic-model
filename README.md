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

## 📁 Repository Structure
