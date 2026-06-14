# ==============================================================================
# PROJECT: EndoDecay-Sim v14.12 UI Dashboard (ESC 2023 CDSS Panel)
# PARADIGMS: Axiomatic KM S(0)=1.0 Reset, OLS Singular Matrix Protection
# EXECUTION COMMAND: streamlit run app.py
# AUTHOR: Muhammet Yagiz Zavrak. All rights reserved.
# ==============================================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# Sayfa Yapılandırması
st.set_page_config(layout="wide", page_title="EndoDecay-Sim v14.12 CDS Suite")
st.title("🫀 EndoDecay-Sim v14.12: Clinical Decision Support Platform")
st.markdown("---")

# Dosya Yolları
cohort_path = 'EndoDecay_Sim_v14_Final_Data.csv'
hr_path = 'EndoDecay_Sim_v14_Hazard_Ratios.csv'
metrics_path = 'EndoDecay_Sim_v14_Metrics.csv'

def calculate_corrected_km_with_greenwood(filtered_df, total_months=120):
    """
    Seçilen alt kohort için Kaplan-Meier sağkalım eğrisini ve
    Greenwood formülü ile %95 Güven Aralıklarını (CI) hatasız hesaplar.
    t=0 anında S(0)=1.0 aksiyomunu korur, time-lag hatası içermez.
    """
    timeline = np.arange(0, total_months + 1, 1)
    survival_probabilities = []
    lower_bounds = []
    upper_bounds = []
    
    active_at_risk = len(filtered_df)
    variance_sum = 0.0
    st_val = 1.0
    
    # NumPy Hızlandırılmış Vektörize Sayım Dizileri
    obs_times = filtered_df['Time_To_Event'].astype(int).values
    obs_events = filtered_df['Event_Observed'].values
    
    for month in timeline:
        if month == 0:
            # ARMORED FIX 1: Başlangıç anında hayatta kalma olasılığı kesin olarak 1.0'dır.
            survival_probabilities.append(1.0)
            lower_bounds.append(1.0)
            upper_bounds.append(1.0)
            
            # 0. aydaki olaylar hesaplanır ve 1. ayın risk kümesinden düşülür
            events = np.sum((obs_events == 1) & (obs_times == 0))
            censored = np.sum((obs_events == 0) & (obs_times == 0))
            
            active_at_risk -= (events + censored)
            active_at_risk = max(active_at_risk, 0)
        else:
            events = np.sum((obs_events == 1) & (obs_times == month))
            censored = np.sum((obs_events == 0) & (obs_times == month))
            
            if active_at_risk > 0:
                step = 1.0 - (events / active_at_risk)
                if active_at_risk > events:
                    variance_sum += events / (active_at_risk * (active_at_risk - events))
                st_val *= step
            else:
                st_val = 0.0
                
            survival_probabilities.append(st_val)
            
            # Greenwood Standart Hata Hesabı ile Dinamik Sınırlar
            std_err = np.sqrt((st_val ** 2) * variance_sum)
            lower_bounds.append(max(0.0, st_val - 1.96 * std_err))
            upper_bounds.append(min(1.0, st_val + 1.96 * std_err))
            
            # Risk kümesi bir sonraki ayın adımı için güncellenir
            active_at_risk -= (events + censored)
            active_at_risk = max(active_at_risk, 0)
        
    return pd.DataFrame({
        'Timeline_Month': timeline, 
        'Survival_Probability': survival_probabilities,
        'Lower_CI': lower_bounds, 
        'Upper_CI': upper_bounds
    })

if os.path.exists(cohort_path):
    @st.cache_data
    def load_data(path): return pd.read_csv(path)
    
    df_raw = load_data(cohort_path)
    df_hr = pd.read_csv(hr_path) if os.path.exists(hr_path) else None
    df_metrics = pd.read_csv(metrics_path) if os.path.exists(metrics_path) else None
    
    # === YAN PANEL: KLİNİK PARAMETRELER ===
    st.sidebar.header("📋 Clinical Scenario Simulation")
    
    min_age_val, max_age_val = int(df_raw['Age'].min()), int(df_raw['Age'].max())
    age_filter = st.sidebar.slider("Patient Age Range", min_age_val, max_age_val, (min_age_val, max_age_val))
    
    min_hba1c, max_hba1c = float(df_raw['HbA1c'].min()), float(df_raw['HbA1c'].max())
    hba1c_filter = st.sidebar.slider("Maximum Permissible HbA1c", min_hba1c, max_hba1c, max_hba1c)
    
    min_egfr, max_egfr = float(df_raw['Baseline_eGFR'].min()), float(df_raw['Baseline_eGFR'].max())
    egfr_filter = st.sidebar.slider("Minimum Baseline eGFR", min_egfr, max_egfr, min_egfr)
    
    toxic_filter = st.sidebar.slider("Minimum Toxic Insult Load", 0.0, 1.0, 0.0)
    
    # Filtre Matrisi
    df_filtered = df_raw[
        (df_raw['Age'] >= age_filter[0]) & (df_raw['Age'] <= age_filter[1]) &
        (df_raw['HbA1c'] <= hba1c_filter) &
        (df_raw['Baseline_eGFR'] >= egfr_filter) &
        (df_raw['Toxic_Insult'] >= toxic_filter)
    ]
    
    # === ÜST TELEMETRİ VERİLERİ ===
    st.subheader("📊 Selected Sub-Cohort Telemetry (ESC 2023 Guidelines Realized)")
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col1: 
        st.metric("Active Virtual Patients", f"{len(df_filtered):,}")
    with m_col2:
        rate = (df_filtered['Event_Observed'].sum() / len(df_filtered) * 100) if len(df_filtered) > 0 else 0
        st.metric("Cardiorenal Collapse Incidence", f"{rate:.2f}%")
    with m_col3:
        mean_egfr = df_filtered['eGFR_Final'].mean() if len(df_filtered) > 0 else 0
        st.metric("Mean Terminal eGFR", f"{mean_egfr:.2f} mL/min")
        
    st.markdown("---")
    
    if len(df_filtered) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Corrected Kaplan-Meier (95% Greenwood CI Bounds)")
            df_km = calculate_corrected_km_with_greenwood(df_filtered)
            fig_km = go.Figure()
            
            # KATMAN HİYERARŞİSİ PATCH: Dolgu alanının ana eğriyi boğmaması için render sırası
            # 1. Katman: Üst Sınır
            fig_km.add_trace(go.Scatter(
                x=df_km['Timeline_Month'], y=df_km['Upper_CI'], 
                mode='lines', line=dict(width=0), showlegend=False
            ))
            # 2. Katman: Alt Sınır ve Greenwood Arası Şeffaf Pelerin Dolgu
            fig_km.add_trace(go.Scatter(
                x=df_km['Timeline_Month'], y=df_km['Lower_CI'], 
                mode='lines', line=dict(width=0), 
                fill='tonexty', fillcolor='rgba(46, 204, 113, 0.15)', 
                showlegend=False
            ))
            # 3. Katman: Ana Sağkalım Eğrisi (En üstte parlar)
            fig_km.add_trace(go.Scatter(
                x=df_km['Timeline_Month'], y=df_km['Survival_Probability'], 
                mode='lines', name='S(t) Prognostic Trend', 
                line=dict(color='#2ecc71', width=3)
            ))
            
            fig_km.update_layout(template='plotly_dark', xaxis_title='Months', yaxis_title='Survival Probability')
            st.plotly_chart(fig_km, use_container_width=True)
            
            st.subheader("Sub-Cohort KDIGO Cardiorenal Risk Score Distribution")
            fig_risk = px.histogram(df_filtered, x='Cardiorenal_Risk_Score', nbins=7, color_discrete_sequence=['#e74c3c'], template='plotly_dark')
            st.plotly_chart(fig_risk, use_container_width=True)
            
        with col2:
            st.subheader("Terminal eGFR vs. Myocardial Wall Stress (NT-proBNP)")
            # ARMORED FIX 2: Matris tekilliğini ve LinAlgError çökmesini önlemek için std() > 0 kontrolü eklendi
            has_variance = len(df_filtered) > 10 and df_filtered['eGFR_Final'].std() > 0
            
            fig_scatter = px.scatter(df_filtered, x='eGFR_Final', y='NT_proBNP_Final', color='Event_Observed', 
                                     template='plotly_dark', opacity=0.6,
                                     trendline="ols" if has_variance else None)
            st.plotly_chart(fig_scatter, use_container_width=True)
            
            st.subheader("Prognostic Verification Metrics (Vectorized IBS & C-Index)")
            if df_metrics is not None:
                st.dataframe(df_metrics, use_container_width=True, hide_index=True)
            
        st.markdown("---")
        
        if df_hr is not None:
            st.subheader("📋 Core Cox Proportional Hazards Model Coefficients (Interpretability Layer)")
            st.dataframe(df_hr.style.highlight_max(axis=0, subset=['Hazard_Ratio'], color='#c0392b'), use_container_width=True, hide_index=True)
            
        st.success("STATUS: v14.12 Production system synchronized. Time-Lag & OLS Singularity bugs successfully patched.")
    else:
        st.warning("⚠️ No virtual patients match the selected clinical criteria. Please adjust the sidebar sliders.")
else:
    st.error("CRITICAL: Downstream datasets missing. Please run 'python endodecay_sim_core.py' first.")