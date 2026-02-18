import numpy as np
import streamlit as st

st.set_page_config(
    page_title="Interactive Stress State Explorer",
    page_icon="⚙️",
    layout="wide",
)

st.markdown("""
<div style="
    background: linear-gradient(90deg, #0b0f2a, #141a3a);
    padding: 1rem 1.5rem;
    border-radius: 12px;
    border: 1px solid #232a55;
    margin-bottom: 1.5rem;
">
<h2 style="margin:0; color:#ec4899;">
    Hemant Nagar
</h2>
<p style="margin:0; color:#c084fc; font-weight:500;">
    Roll No: 2024UCS0093
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Sora:wght@300;600;800&display=swap');

:root {
    --bg:       #0b0f2a;
    --surface:  #141a3a;
    --border:   #232a55;
    --accent:   #a855f7;
    --pink:     #ec4899;
    --purple:   #c084fc;
    --blue:     #3b82f6;
    --text:     #f1f5ff;
    --muted:    #9aa4d6;
}

html, body, [class*="css"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Sora', sans-serif;
}

section[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}

.stSlider > div > div > div > div {
    background: var(--accent) !important;
}

.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    text-align: center;
}

.metric-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
}

.metric-label {
    font-size: .8rem;
    color: var(--muted);
    letter-spacing: .06em;
    text-transform: uppercase;
    margin-bottom: .3rem;
}

.eq-banner {
    background: linear-gradient(135deg, #141a3a 0%, #0b0f2a 100%);
    border: 1px solid var(--accent);
    border-radius: 14px;
    padding: 1.4rem 2rem;
    margin-bottom: 1.6rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem;
    color: var(--accent);
    text-align: center;
    box-shadow: 0 0 40px rgba(168,85,247,.25);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style='margin:0; font-size:2.4rem; letter-spacing:-.02em'>
    Interactive Stress State <span style='color:#ec4899'>Explorer</span>
</h1>
<p style='color:#9aa4d6; font-size:.95rem; margin-top:.4rem; margin-bottom:1.4rem'>
    Visualizing plane stress transformation and Mohr’s Circle
</p>
""", unsafe_allow_html=True)

st.markdown("""
<div class='eq-banner'>
    σ<sub>x'</sub> = (σ<sub>x</sub> + σ<sub>y</sub>)/2
    + (σ<sub>x</sub> − σ<sub>y</sub>)/2 · cos(2θ)
    + τ<sub>xy</sub> · sin(2θ)
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='eq-banner'>
    τ<sub>x'y'</sub> = −(σ<sub>x</sub> − σ<sub>y</sub>)/2 · sin(2θ)
    + τ<sub>xy</sub> · cos(2θ)
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Parameters")
    sigma_x  = st.slider("σₓ  (MPa)", -200, 200, 60, step=5)
    sigma_y  = st.slider("σᵧ  (MPa)", -200, 200, 30, step=5)
    tau_xy   = st.slider("τₓᵧ (MPa)", -150, 150, 10, step=5)
    theta    = st.slider("θ (°)", -180, 180, 30, step=1)

theta_rad = np.radians(theta)
avg       = (sigma_x + sigma_y) / 2
diff      = (sigma_x - sigma_y) / 2
sx_prime  = avg + diff * np.cos(2 * theta_rad) + tau_xy * np.sin(2 * theta_rad)
R         = np.sqrt(diff**2 + tau_xy**2)
sigma1    = avg + R
sigma2    = avg - R

c1, c2, c3, c4 = st.columns(4)
cards = [
    (c1, f"{sx_prime:.2f} MPa", "σₓ' at θ", "#ec4899"),
    (c2, f"{sigma1:.2f} MPa", "Principal σ₁", "#a855f7"),
    (c3, f"{sigma2:.2f} MPa", "Principal σ₂", "#c084fc"),
    (c4, f"{R:.2f} MPa", "Max Shear (R)", "#3b82f6"),
]

for col, val, label, color in cards:
    col.markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>{label}</div>
        <div class='metric-value' style='color:{color}'>{val}</div>
    </div>
    """, unsafe_allow_html=True)

import plotly.graph_objects as go

theta_sweep = np.linspace(-180, 180, 720)
sx_sweep = avg + diff * np.cos(2 * np.radians(theta_sweep)) + tau_xy * np.sin(2 * np.radians(theta_sweep))
sy_sweep = avg - diff * np.cos(2 * np.radians(theta_sweep)) - tau_xy * np.sin(2 * np.radians(theta_sweep))
txy_sweep = -diff * np.sin(2 * np.radians(theta_sweep)) + tau_xy * np.cos(2 * np.radians(theta_sweep))

col_left, col_right = st.columns([3, 2])

with col_left:
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(x=theta_sweep, y=sx_sweep,
                                  name="σx'", line=dict(color="#ec4899", width=2.5)))
    fig_line.add_trace(go.Scatter(x=theta_sweep, y=sy_sweep,
                                  name="σy'", line=dict(color="#a855f7", width=2, dash="dot")))
    fig_line.add_trace(go.Scatter(x=theta_sweep, y=txy_sweep,
                                  name="τx'y'", line=dict(color="#3b82f6", width=2, dash="dash")))
    fig_line.add_trace(go.Scatter(x=[theta], y=[sx_prime],
                                  mode="markers",
                                  marker=dict(size=10, color="#c084fc")))

    fig_line.update_layout(
        paper_bgcolor="#0b0f2a",
        plot_bgcolor="#141a3a",
        font=dict(color="#f1f5ff"),
        height=350,
    )

    st.plotly_chart(fig_line, use_container_width=True)

with col_right:
    circle_th = np.linspace(0, 2*np.pi, 400)
    cx = avg + R * np.cos(circle_th)
    cy = R * np.sin(circle_th)

    fig_mohr = go.Figure()
    fig_mohr.add_trace(go.Scatter(x=cx, y=cy,
                                  mode="lines",
                                  line=dict(color="#a855f7", width=2.5)))
    fig_mohr.update_layout(
        paper_bgcolor="#0b0f2a",
        plot_bgcolor="#141a3a",
        font=dict(color="#f1f5ff"),
        height=350,
        xaxis=dict(scaleanchor="y")
    )

    st.plotly_chart(fig_mohr, use_container_width=True)

st.markdown("""
### 📘 Understanding the Stress Transformation Equations

When a 2D stress element is rotated by an angle **θ** from the original x-axis,  
the normal and shear stresses acting on the rotated face change.
""")

st.markdown("## 🔷 Normal Stress on Rotated Face")

st.latex(r"""
\sigma_{x'} =
\frac{\sigma_x + \sigma_y}{2}
+ \frac{\sigma_x - \sigma_y}{2}\cos(2\theta)
+ \tau_{xy}\sin(2\theta)
""")

st.markdown("""
This equation tells us how the **normal stress varies with rotation angle**.

- The first term represents the **average normal stress**
- The cosine term controls variation due to difference in normal stresses
- The sine term accounts for the original shear stress
""")

st.markdown("## 🔷 Shear Stress on Rotated Face")

st.latex(r"""
\tau_{x'y'} =
-\frac{\sigma_x - \sigma_y}{2}\sin(2\theta)
+ \tau_{xy}\cos(2\theta)
""")

st.markdown("""
This describes how **shear stress varies with rotation**.
""")

st.markdown("""
### 🎯 Physical Meaning

- As θ changes, the stress state rotates.
- The variation follows a sinusoidal pattern.
- The maximum and minimum normal stresses are called **principal stresses**.
- When shear stress becomes zero → we are at a principal orientation.
- These relationships form **Mohr’s Circle**, a graphical representation of stress transformation.

In the plots below:

- The left graph shows stress variation with rotation angle θ.
- The right graph shows Mohr’s Circle representation.
""")
