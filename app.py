"""
Streamlit app — Stress Transformation Equation Visualizer
──────────────────────────────────────────────────────────
Run with:
    streamlit run app.py

Requirements:
    pip install streamlit manim numpy
"""

import os
import subprocess
import tempfile
import shutil
import numpy as np
import streamlit as st

st.set_page_config(
    page_title="Stress Transformation",
    page_icon="⚙️",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Sora:wght@300;600;800&display=swap');

:root {
    --bg:       #0d1117;
    --surface:  #161b22;
    --border:   #30363d;
    --accent:   #58a6ff;
    --green:    #56d364;
    --orange:   #f1c40f;
    --red:      #f78166;
    --purple:   #bc8cff;
    --text:     #e6edf3;
    --muted:    #8b949e;
}

html, body, [class*="css"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Sora', sans-serif;
}

h1, h2, h3 { font-family: 'Sora', sans-serif; font-weight: 800; }

/* sidebar */
section[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}

/* sliders */
.stSlider > div > div > div > div { background: var(--accent) !important; }

/* buttons */
.stButton > button {
    background: var(--accent);
    color: var(--bg);
    font-family: 'JetBrains Mono', monospace;
    font-weight: 700;
    border: none;
    border-radius: 8px;
    padding: 0.55rem 1.4rem;
    letter-spacing: .04em;
    transition: all .18s ease;
}
.stButton > button:hover {
    background: #79c0ff;
    transform: translateY(-2px);
    box-shadow: 0 4px 20px rgba(88,166,255,.35);
}

/* metric cards */
.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    text-align: center;
}
.metric-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2.1rem;
    font-weight: 700;
}
.metric-label {
    font-size: .8rem;
    color: var(--muted);
    letter-spacing: .06em;
    text-transform: uppercase;
    margin-bottom: .3rem;
}

/* equation banner */
.eq-banner {
    background: linear-gradient(135deg, #161b22 0%, #0d1117 100%);
    border: 1px solid var(--accent);
    border-radius: 14px;
    padding: 1.4rem 2rem;
    margin-bottom: 1.6rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem;
    color: var(--accent);
    text-align: center;
    box-shadow: 0 0 40px rgba(88,166,255,.08);
}

/* plot container */
.plot-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1rem;
    margin-top: .5rem;
}

/* video box */
.video-wrap {
    border: 2px solid var(--accent);
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 0 40px rgba(88,166,255,.15);
}

/* section labels */
.section-tag {
    display: inline-block;
    background: rgba(88,166,255,.12);
    color: var(--accent);
    font-family: 'JetBrains Mono', monospace;
    font-size: .7rem;
    letter-spacing: .1em;
    padding: .25rem .7rem;
    border-radius: 999px;
    margin-bottom: .6rem;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)

# ── Title ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='margin-bottom:0.5rem'>
    <span class='section-tag'>Solid mechanics assignment-2024UCS0094(Himanshu)</span>
</div>
<h1 style='margin:0; font-size:2.4rem; letter-spacing:-.02em'>
    Stress Transformation <span style='color:#58a6ff'>Visualizer</span>
</h1>
<p style='color:#8b949e; font-size:.95rem; margin-top:.4rem; margin-bottom:1.4rem'>
    Interactive explorer for the plane-stress rotation equation with Manim animation
</p>
""", unsafe_allow_html=True)

# ── Equation banner ────────────────────────────────────────────────────────────
st.markdown("""
<div class='eq-banner'>
    σ<sub>x'</sub> = (σ<sub>x</sub> + σ<sub>y</sub>)/2
    &nbsp;+&nbsp; (σ<sub>x</sub> − σ<sub>y</sub>)/2 · cos(2θ)
    &nbsp;+&nbsp; τ<sub>xy</sub> · sin(2θ)
</div>
""", unsafe_allow_html=True)
st.markdown("""
<div class='eq-banner'>
    τ<sub>x'y'</sub> = −(σ<sub>x</sub> − σ<sub>y</sub>)/2 · sin(2θ)
    &nbsp;+&nbsp; τ<sub>xy</sub> · cos(2θ)
</div>
""", unsafe_allow_html=True)

# ── Sidebar sliders ────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("Parameters")
    st.markdown("---")

    sigma_x  = st.slider("σₓ  (MPa)", -200, 200, 80,  step=5)
    sigma_y  = st.slider("σᵧ  (MPa)", -200, 200, 40,  step=5)
    tau_xy   = st.slider("τₓᵧ (MPa)", -150, 150, 20,  step=5)
    theta    = st.slider("θ   (°)",   -180, 180, 30,  step=1)

    st.markdown("---")
    st.markdown("Animation Quality")
    quality  = st.selectbox("Render quality", [
        ("Low (fast)",   "l"),
        ("Medium",       "m"),
        ("High",         "h"),
    ], format_func=lambda x: x[0])
    scene    = st.selectbox("Scene", [
        "StressTransformation",
        "StressPolarPlot",
    ])
    render_btn = st.button("▶ Render Animation", use_container_width=True)
    st.markdown("---")
theta_rad = np.radians(theta)
avg       = (sigma_x + sigma_y) / 2
diff      = (sigma_x - sigma_y) / 2
sx_prime  = avg + diff * np.cos(2 * theta_rad) + tau_xy * np.sin(2 * theta_rad)
R         = np.sqrt(diff**2 + tau_xy**2)
sigma1    = avg + R
sigma2    = avg - R
theta_p   = 0.5 * np.degrees(np.arctan2(tau_xy, diff))  # principal angle
c1, c2, c3, c4 = st.columns(4)
cards = [
    (c1, f"{sx_prime:.2f} MPa", "σₓ' at θ",       "#58a6ff"),
    (c2, f"{sigma1:.2f} MPa",   "Principal σ₁",    "#56d364"),
    (c3, f"{sigma2:.2f} MPa",   "Principal σ₂",    "#f78166"),
    (c4, f"{R:.2f} MPa",        "Max Shear (R)",   "#f1c40f"),
]
for col, val, label, color in cards:
    col.markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>{label}</div>
        <div class='metric-value' style='color:{color}'>{val}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
try:
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots

    theta_sweep = np.linspace(-180, 180, 720)
    sx_sweep = avg + diff * np.cos(2 * np.radians(theta_sweep)) + tau_xy * np.sin(2 * np.radians(theta_sweep))
    sy_sweep = avg - diff * np.cos(2 * np.radians(theta_sweep)) - tau_xy * np.sin(2 * np.radians(theta_sweep))
    txy_sweep = -diff * np.sin(2 * np.radians(theta_sweep)) + tau_xy * np.cos(2 * np.radians(theta_sweep))

    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown("<div class='section-tag'>σₓ' vs θ Plot</div>", unsafe_allow_html=True)
        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=theta_sweep, y=sx_sweep,
            name="σx'", line=dict(color="#58a6ff", width=2.5),
            hovertemplate="θ=%{x:.1f}°<br>σx'=%{y:.2f} MPa<extra></extra>"
        ))
        fig_line.add_trace(go.Scatter(
            x=theta_sweep, y=sy_sweep,
            name="σy'", line=dict(color="#79c0ff", width=2, dash="dot"),
            hovertemplate="θ=%{x:.1f}°<br>σy'=%{y:.2f} MPa<extra></extra>"
        ))
        fig_line.add_trace(go.Scatter(
            x=theta_sweep, y=txy_sweep,
            name="τx'y'", line=dict(color="#56d364", width=2, dash="dash"),
            hovertemplate="θ=%{x:.1f}°<br>τ=%{y:.2f} MPa<extra></extra>"
        ))
        fig_line.add_trace(go.Scatter(
            x=[theta], y=[sx_prime],
            name=f"θ={theta}°",
            mode="markers+text",
            marker=dict(size=12, color="#f1c40f", symbol="diamond"),
            text=[f"  {sx_prime:.1f}"], textposition="middle right",
            textfont=dict(color="#f1c40f", size=11)
        ))
        fig_line.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font=dict(family="JetBrains Mono", color="#e6edf3"),
            xaxis=dict(title="θ (degrees)", gridcolor="#21262d",
                       showline=True, linecolor="#30363d"),
            yaxis=dict(title="Stress (MPa)", gridcolor="#21262d",
                       showline=True, linecolor="#30363d"),
            legend=dict(bgcolor="#161b22", bordercolor="#30363d", borderwidth=1),
            margin=dict(l=50, r=20, t=20, b=50),
            height=340,
        )
        st.plotly_chart(fig_line, use_container_width=True)

    with col_right:
        st.markdown("<div class='section-tag'>Mohr's Circle</div>", unsafe_allow_html=True)
        # circle points
        circle_th = np.linspace(0, 2 * np.pi, 400)
        cx = avg + R * np.cos(circle_th)
        cy = R * np.sin(circle_th)

        fig_mohr = go.Figure()
        fig_mohr.add_trace(go.Scatter(
            x=cx, y=cy, mode="lines",
            line=dict(color="#58a6ff", width=2.5),
            name="Mohr's Circle", showlegend=False
        ))
        # points A and B
        fig_mohr.add_trace(go.Scatter(
            x=[sigma_x, sigma_y], y=[tau_xy, -tau_xy],
            mode="markers+text",
            marker=dict(size=10, color=["#f78166", "#79c0ff"]),
            text=["A(σx,τxy)", "B(σy,-τxy)"],
            textposition=["top right", "bottom left"],
            textfont=dict(size=10),
            name="Stress Points"
        ))
        # diameter line
        fig_mohr.add_trace(go.Scatter(
            x=[sigma_x, sigma_y], y=[tau_xy, -tau_xy],
            mode="lines", line=dict(color="#30363d", width=1.5, dash="dot"),
            showlegend=False
        ))
        # center
        fig_mohr.add_trace(go.Scatter(
            x=[avg], y=[0], mode="markers+text",
            marker=dict(size=8, color="#e3b341"),
            text=[f"C={avg:.0f}"], textposition="bottom center",
            textfont=dict(size=10, color="#e3b341"),
            name="Center"
        ))
        # principal stresses
        fig_mohr.add_trace(go.Scatter(
            x=[sigma1, sigma2], y=[0, 0], mode="markers+text",
            marker=dict(size=9, color=["#56d364", "#f1c40f"], symbol="circle-open"),
            text=[f"σ₁={sigma1:.0f}", f"σ₂={sigma2:.0f}"],
            textposition=["top right", "top left"],
            textfont=dict(size=10),
            name="Principal Stresses"
        ))

        fig_mohr.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
            font=dict(family="JetBrains Mono", color="#e6edf3"),
            xaxis=dict(title="σ (MPa)", gridcolor="#21262d",
                       showline=True, linecolor="#30363d", scaleanchor="y"),
            yaxis=dict(title="τ (MPa)", gridcolor="#21262d",
                       showline=True, linecolor="#30363d"),
            legend=dict(bgcolor="#161b22", bordercolor="#30363d", borderwidth=1,
                        font=dict(size=9)),
            margin=dict(l=50, r=20, t=20, b=50),
            height=340,
        )
        st.plotly_chart(fig_mohr, use_container_width=True)

except ImportError:
    st.warning("plotly not installed")
MANIM_SCRIPT = os.path.join(os.path.dirname(__file__), "stress_animation.py")

def inject_params(sigma_x, sigma_y, tau_xy, theta):
    with open(MANIM_SCRIPT) as f:
        src = f.read()
    patch = (
        f"    CONFIG_PARAMS = dict(\n"
        f"        sigma_x={sigma_x},\n"
        f"        sigma_y={sigma_y},\n"
        f"        tau_xy={tau_xy},\n"
        f"        theta_deg={theta},\n"
        f"    )"
    )
    import re
    patched = re.sub(
        r"CONFIG_PARAMS\s*=\s*dict\([^)]*\)", patch.strip(), src
    )
    tmp = tempfile.NamedTemporaryFile(suffix=".py", delete=False, mode="w")
    tmp.write(patched)
    tmp.close()
    return tmp.name


if render_btn:
    with st.spinner("🎬 Rendering Manim animation… this may take 30–120 s"):
        q_flag = quality[1]  # "ql", "qm", or "qh"
        tmp_script = inject_params(sigma_x, sigma_y, tau_xy, theta)
        out_dir = tempfile.mkdtemp()

        cmd = [
            "manim", "render",
            "-q", q_flag,
            "--media_dir", out_dir,
            "--disable_caching",
            tmp_script,
            scene,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        os.unlink(tmp_script)

        if proc.returncode == 0:
            # find the rendered mp4
            video_path = None
            for root, dirs, files in os.walk(out_dir):
                for f in files:
                    if f.endswith(".mp4") and scene in f:
                        video_path = os.path.join(root, f)
                        break

            if video_path:
                st.markdown("<div class='section-tag'>🎬 Rendered Animation</div>",
                            unsafe_allow_html=True)
                with open(video_path, "rb") as vf:
                    st.video(vf.read())
                st.success("Animation rendered successfully!")
            else:
                st.error("Render finished but video file not found.")
                st.code(proc.stdout[-2000:])
        else:
            st.error("Manim render failed. Check logs below.")
            st.code(proc.stderr[-3000:])

        shutil.rmtree(out_dir, ignore_errors=True)

# ── Formula derivation expander ────────────────────────────────────────────────
with st.expander("📐 About the Stress Transformation Equation"):
    st.markdown("""
    **Plane Stress Rotation**

    When a stress element is rotated by angle **θ** from the original x-axis,
    the normal stress on the rotated face σₓ' is given by:

    > σₓ' = (σₓ + σᵧ)/2  +  (σₓ − σᵧ)/2 · cos 2θ  +  τₓᵧ · sin 2θ

    **Variables:**
    | Symbol | Meaning |
    |--------|---------|
    | σₓ, σᵧ | Normal stresses on original faces |
    | τₓᵧ | Shear stress on original element |
    | θ | Rotation angle from x-axis |
    | σₓ' | Normal stress on rotated face |

    **Mohr's Circle** is the graphical equivalent — every point on the circle
    represents a stress state for a particular rotation angle.  
    The centre is at `C = (σₓ + σᵧ)/2` and the radius is `R = √[((σₓ−σᵧ)/2)² + τₓᵧ²]`.

    **Principal Stresses** occur when the shear stress is zero:
    > σ₁,₂ = C ± R
    """)

# # ── Footer ─────────────────────────────────────────────────────────────────────
# st.markdown("---")
# st.markdown(
#     "<p style='color:#484f58; font-size:.8rem; text-align:center;'>"
#     "Stress Transformation Visualizer · Built with Streamlit + Manim + Plotly"
#     "</p>",
#     unsafe_allow_html=True

# )
