<p align="center">
  <img src="https://img.shields.io/badge/QSAR-Cannabinoids-2d5016?style=for-the-badge&logo=molecule&logoColor=white" alt="QSAR Cannabinoids"/>
  <img src="https://img.shields.io/badge/SVM-Support Vector Machines-4a7c23?style=for-the-badge" alt="SVM"/>
  <img src="https://img.shields.io/badge/Cheminformatics-Case Study-6b9e3a?style=for-the-badge" alt="Cheminformatics"/>
</p>

<h1 align="center">QSAR Modeling of Analgesic Cannabinoids</h1>
<h3 align="center">Dual Feature Selection & Support Vector Machines</h3>

<p align="center">
  <em>A cheminformatics case study for predicting pIC50 of cannabinoid compounds</em>
</p>

---

## 📜 Publication

This repository accompanies the peer-reviewed article:

> **QSAR Modeling of Analgesic Cannabinoids via Dual Feature Selection and Support Vector Machines: A Cheminformatics Case Study**

Accepted for publication in the **Brazilian Journal of Applied Computing (RBCA)** — April 2026, Volume 18, Number 1  
**ISSN:** 2176-6649

---

## 👥 Authors

| Author | Affiliation |
|--------|-------------|
| **Rosalvo Ferreira de Oliveira Neto** — [rosalvo.oliveira@univasf.edu.br](mailto:rosalvo.oliveira@univasf.edu.br) | Associate Professor, Computer Engineering, Campus Juazeiro, Universidade Federal do Vale do São Francisco (Univasf), Juazeiro, Bahia, Brazil |
| **Edilson Beserra de Alencar Filho** — [edilson.beserra@univasf.edu.br](mailto:edilson.beserra@univasf.edu.br) | Associate Professor, Pharmacy, Permanent Member of the Graduate Program in Biosciences, Campus Petrolina-Centro, Univasf, Petrolina, Pernambuco, Brazil |
| **Allysson Layr dos Santos Ferreira** — [allysson.layr@discente.univasf.edu.br](mailto:allysson.layr@discente.univasf.edu.br) | Master's Student, Graduate Program in Biosciences, Campus Petrolina-Centro, Univasf, Petrolina, Pernambuco, Brazil |
| **Daniel Alencar Penha Carvalho** — [daniel.apcarvalho@discente.univasf.edu.br](mailto:daniel.apcarvalho@discente.univasf.edu.br) | Undergraduate Student, Computer Engineering, Campus Juazeiro, Univasf, Juazeiro, Bahia, Brazil |

---

## 🧬 Overview

This project presents a Quantitative Structure-Activity Relationship (QSAR) model for predicting the analgesic activity of cannabinoid compounds. The methodology combines:

- **Dual feature selection** — Rigorous variable selection for optimal predictive performance
- **Support Vector Regression (SVR)** — Machine learning for continuous pIC50 prediction
- **Min-Max normalization** — Preprocessing pipeline for molecular descriptors

The model predicts **pIC50** values from 29 molecular descriptors selected through the dual feature selection approach described in the article.

---

## 📁 Repository Structure

```
qsar-cannabinoids-svm/
├── data/
│   ├── original.xlsx              # Original dataset
│   └── preprocessing_input_model.csv  # Preprocessed data used for model training
├── model/
│   ├── min_max_scaler.pkl         # Trained MinMaxScaler
│   └── modelo_svr.pkl             # Trained SVR model
├── src/
│   └── inference.py               # Inference utilities
├── inference.ipynb                # Interactive inference notebook
├── requirements.txt               # Python dependencies
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/qsar-cannabinoids-svm.git
cd qsar-cannabinoids-svm
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run inference

Open the Jupyter notebook for an interactive experience:

```bash
jupyter notebook inference.ipynb
```

Or use the Python API directly:

```python
from src.inference import QSARPredictor

predictor = QSARPredictor()
result = predictor.predict(
    Mi=1.1188918367346898,
    PW4=0.19440626710307102,
    # ... (all 29 descriptors)
)
print(f"Predicted pIC50: {result:.4f}")
```

---

## 📊 Model Features

The model uses **29 molecular descriptors** (in order):

| Category | Descriptors |
|----------|-------------|
| **Constitutional** | Mi, PW4, CMBL |
| **Topological** | VE2sign_D, VE2_H2, SpMAD_D_Dt, MATS8i, GGI10 |
| **3D / WHIM** | SpMax6_Bh_e, SpMax6_Bh_i, SpMin1_Bh_s |
| **2D / Other** | SM14_EA, TDB10p, Mor10i, P2v, G1e, E3e, G2i |
| **HATS** | HATS7u, HATS5p, HATS6p, HATS2i |
| **RDF** | R6p, R8p_plus |
| **Binary** | B04NN, B06CN, B06NCl, B10OCl |
| **BLTF** | BLTF96 |

---

## 📖 Citation

If you use this model or code in your research, please cite:

```bibtex
@article{qsar_cannabinoids_2026,
  title={QSAR Modeling of Analgesic Cannabinoids via Dual Feature Selection and Support Vector Machines: A Cheminformatics Case Study},
  journal={Revista Brasileira de Computação Aplicada},
  volume={18},
  number={1},
  year={2026},
  issn={2176-6649}
}
```

---

## 📄 License

This project is released under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <sub>Built with ❤️ for cheminformatics research</sub>
</p>
