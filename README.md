# EndoDecay-Sim v14.12: Deployment & User Guide

Welcome to the official deployment repository for **EndoDecay-Sim v14.12**. This deployment framework functions as a production-grade, hybrid computational medicine platform designed to simulate longitudinal endothelial failure and multi-systemic cardiorenal multimorbidity cascades. 

---

## 🌐 Live Interactive Dashboard
You can access and test the live, reactive web application deployed on Streamlit Cloud without installing any local dependencies:
👉 **[Live Simulation Demo Link](https://endodecay-sim-app-jp4wufjjemvbsnxxyj9xev.streamlit.app/)**

---

## 📊 Zenodo Repository Metadata (For Official Registry)

When archiving this project version on Zenodo to generate your permanent DOI, utilize the following standardized academic metadata block:

* **Publication Title:** `EndoDecay-Sim v14.12: Hybrid In-Silico Digital Twin Platform for Cardiorenal Multimorbidity Tracking with Homomorphic Encryption Protocol`
* **Resource Type:** Software / Dataset Suite
* **Keywords:** `In-Silico Digital Twin`, `Stochastic Differential Equations`, `Milstein Scheme`, `Cardiorenal Multimorbidity`, `Paillier Homomorphic Encryption`, `Computational Endocrinology`, `Streamlit UI`, `Open Science`, `Differential Privacy`

### Official Abstract / Description:
```text
EndoDecay-Sim v14.12 introduces an advanced computational framework establishing a mechanics-driven digital twin for longitudinal endothelial degradation and systemic cardiorenal multimorbidity tracking. Utilizing a multivariate synthetic population generator (N=10,000), the platform models microvascular decay across a 120-month clinical horizon via a vectorized, HPC-optimized Milstein SDE solver. Organ cross-talk is captured continuously through an integrated PhysiologicalFeedbackTopology. To preserve clinical data privacy, a federated 2048-bit Paillier Homomorphic Encryption protocol is deployed, now enhanced with L2-Norm Clipping for robust Differential Privacy (DP). The Streamlit interface presents a physician decision support dashboard featuring real-time Kaplan-Meier survival curves with Greenwood CI bounds and OLS multi-organ scatter alignments.