# EndoDecay-Sim v14.12: Deployment & User Guide

Welcome to the official deployment repository for **EndoDecay-Sim v14.12**. This deployment framework functions as a production-grade, hybrid computational medicine platform designed to simulate longitudinal endothelial failure and multi-systemic cardiorenal multimorbidity cascades. 

---

## 🌐 Live Interactive Dashboard
You can access and test the live, reactive web application deployed on Streamlit Cloud without installing any local dependencies:
👉 **[Live Simulation Demo Link](https://endodecay-sim-app-jp4wufjjemvbsnxxyj9xev.streamlit.app/)**

---

## 🚀 Local Deployment & Installation

If you wish to clone this repository and execute the computational twin or the physician decision support dashboard locally, follow these standardized CLI deployment steps:

### 1. Clone the Repository
```bash
git clone [https://github.com/Myagizzavrak/endodecay-sim-app2-.git](https://github.com/Myagizzavrak/endodecay-sim-app2-.git)
cd endodecay-sim-app2-
2. Install Package Dependencies
Ensure you have Python 3.9+ installed, then execute:

Bash
pip install -r requirements.txt
3. Run the Computational Core Engine
To execute the vectorized Milstein SDE solver, train the scikit-survival models, and output the physical clinical matrices, run:

Bash
python endodecay_sim_core.py
4. Launch the Streamlit CDSS Dashboard
To spin up the interactive clinical interface locally on your localhost web browser, run:

Bash
streamlit run app.py
📂 Repository Structure & Validation Files
This repository comprises the following architectural assets and verification logs required for full computational replication:

endodecay_sim_core.py: The core computational twin engine hosting the HPC vectorized SDE solver, HE+DP cryptographic protocol, and scikit-survival machine learning pipelines.

app.py: The production-grade Streamlit frontend implementation providing physician decision support, time-lag corrected Kaplan-Meier models, and singularity-protected OLS telemetry.

requirements.txt: The definitive list of pinned package dependencies (numpy, pandas, scikit-survival, phe, plotly, streamlit).

EndoDecay_Sim_v14_Final_Data.csv: The primary 11-column physiological outcome matrix tracking 10,000 virtual subjects across a 120-month clinical timeline.

EndoDecay_Sim_v14_Survival_Data.csv: High-resolution month-by-month baseline Kaplan-Meier survival probabilities.

EndoDecay_Sim_v14_Hazard_Ratios.csv: Verified Cox Proportional Hazards risk coefficients and log-hazard ratios for interpretability.

EndoDecay_Sim_v14_Metrics.csv: Vectorized performance benchmarks verifying model validation statistics (Concordance Index and Integrated Brier Score).

📊 Zenodo Repository Metadata (For Official Registry)
When archiving this project version on Zenodo to generate your permanent DOI, utilize the following standardized academic metadata block:

Publication Title: EndoDecay-Sim: A Hybrid In-Silico Digital Twin Platform for Cardiorenal Multimorbidity Tracking with Homomorphic Encryption

Resource Type: Software / Dataset Suite

Keywords: In-Silico Digital Twin, Stochastic Differential Equations, Milstein Scheme, Cardiorenal Multimorbidity, Paillier Homomorphic Encryption, Computational Endocrinology, Streamlit UI, Open Science, Differential Privacy

Project Source Repository: https://github.com/Myagizzavrak/endodecay-sim-app2-

Official Abstract / Description:
EndoDecay-Sim v14.12 introduces an advanced computational framework establishing a mechanics-driven digital twin for longitudinal endothelial degradation and systemic cardiorenal multimorbidity tracking. Utilizing a multivariate synthetic population generator (N=10,000), the platform models microvascular decay across a 120-month clinical horizon via a vectorized, HPC-optimized Milstein SDE solver. Organ cross-talk is captured continuously through an integrated EnhancedCardiorenalTopology spanning Endothelium, Heart, Kidney, Inflammation, and Metabolism axes. To preserve clinical data privacy, a federated 2048-bit Paillier Homomorphic Encryption protocol is deployed, enhanced with L2-Norm Clipping for robust Differential Privacy (DP) running a true weighted FedAvg pipeline. The Streamlit interface presents a physician decision support dashboard featuring real-time Kaplan-Meier survival curves with Greenwood CI bounds and OLS multi-organ scatter alignments.

🔓 Open-Science and Licensing
Released under the Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0) license. Developed as an independent research project to foster global computational reproducibility, in-silico validation, and open-access collaborative frameworks across mathematical endocrinology, cardiology, nephrology, and computer science.

Copyright (c) 2026 Muhammet Yağız Zavrak. All rights reserved.
