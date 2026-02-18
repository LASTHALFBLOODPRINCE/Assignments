# 🔧 Stress Transformation Visualizer

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B.svg)](https://streamlit.io)
[![Manim](https://img.shields.io/badge/Manim-Community-orange.svg)](https://www.manim.community/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An interactive web application for visualizing **plane stress transformation** in solid mechanics. Built with Streamlit, Manim, and Plotly for educational purposes.

![Stress Transformation Banner](https://img.shields.io/badge/Solid_Mechanics-Assignment_2024-58a6ff?style=for-the-badge)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Theory](#theory)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

---

## 🎯 Overview

This tool helps students and engineers understand **stress transformation** in plane stress conditions. It provides:

- **Interactive parameter controls** for stress components (σₓ, σᵧ, τₓᵧ) and rotation angle (θ)
- **Real-time calculations** of transformed stresses, principal stresses, and maximum shear stress
- **Dynamic plots** showing stress variation with angle and Mohr's Circle
- **Animated explanations** using Manim for deeper understanding

Perfect for solid mechanics courses, homework assignments, and exam preparation.

---

## ✨ Features

### 🎛️ Interactive Controls
- Sliders for adjusting stress components and rotation angle
- Real-time updates of all calculations and plots
- Range: σ ∈ [-200, 200] MPa, τ ∈ [-150, 150] MPa, θ ∈ [-180°, 180°]

### 📊 Visualization
- **Stress vs. Angle Plot**: Shows σₓ', σᵧ', and τₓ'ᵧ' as functions of θ
- **Mohr's Circle**: Interactive plot with labeled stress states and principal stresses
- **Metric Cards**: Display key values (σₓ', σ₁, σ₂, max shear stress)

### 🎬 Manim Animations
- Generate high-quality educational animations
- Multiple rendering quality options (Low/Medium/High)
- Two scene options:
  - `StressTransformation`: Complete transformation visualization
  - `StressPolarPlot`: Polar plot representation

### 🎨 Modern UI
- Dark theme with custom GitHub-inspired styling
- Responsive layout using CSS Grid and Flexbox
- Typography: Sora (headings) + JetBrains Mono (code/metrics)

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- FFmpeg (for Manim video rendering)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/stressAssignment.git
cd stressAssignment
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**requirements.txt** should contain:
```
streamlit>=1.28.0
manim>=0.17.0
numpy>=1.24.0
plotly>=5.14.0
```

### Step 3: Install FFmpeg (if not already installed)

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

---

## 💻 Usage

### Running the App

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`.

### Using the Interface

1. **Adjust Parameters** (left sidebar):
   - Set σₓ, σᵧ, τₓᵧ using sliders
   - Change rotation angle θ
   
2. **View Results**:
   - Metric cards show calculated values instantly
   - Plots update in real-time
   
3. **Generate Animation** (optional):
   - Select render quality (Low recommended for quick preview)
   - Choose scene type
   - Click "▶ Render Animation"
   - Wait 30-120 seconds for rendering

### Example Use Case

**Problem**: A steel element has σₓ = 80 MPa, σᵧ = 40 MPa, τₓᵧ = 20 MPa. Find the normal stress on a plane rotated 30° counterclockwise.

**Solution**:
1. Set sliders to: σₓ = 80, σᵧ = 40, τₓᵧ = 20, θ = 30
2. Read σₓ' from the metric card → **86.60 MPa**
3. Verify graphically on the plots

---

## 📐 Theory

### Stress Transformation Equations

For a plane stress element rotated by angle **θ**:

**Normal stress on rotated face:**
```
σₓ' = (σₓ + σᵧ)/2 + (σₓ − σᵧ)/2 · cos(2θ) + τₓᵧ · sin(2θ)
```

**Shear stress on rotated face:**
```
τₓ'ᵧ' = −(σₓ − σᵧ)/2 · sin(2θ) + τₓᵧ · cos(2θ)
```

### Mohr's Circle

Graphical representation where:
- **Center**: C = (σₓ + σᵧ)/2
- **Radius**: R = √[((σₓ − σᵧ)/2)² + τₓᵧ²]

### Principal Stresses

Maximum and minimum normal stresses (zero shear):
```
σ₁ = C + R  (maximum)
σ₂ = C − R  (minimum)
```

### Maximum Shear Stress

```
τₘₐₓ = R = (σ₁ − σ₂)/2
```

Occurs at θ = θₚ ± 45°, where θₚ is the principal angle.

---

## 📁 Project Structure

```
stressAssignment/
│
├── app.py                  # Main Streamlit application
├── stress_animation.py     # Manim animation scenes
├── requirements.txt        # Python dependencies
├── README.md              # This file
│
└── .vscode/
    └── settings.json      # VS Code configuration
```

### Key Files

- **[app.py](app.py)**: Contains the Streamlit UI, calculations, and plotting logic
- **[stress_animation.py](stress_animation.py)**: Manim scenes for generating educational animations
- **[requirements.txt](requirements.txt)**: Lists all required Python packages

---

## 🖼️ Screenshots

### Main Interface
*(Add screenshot of the main app interface showing sliders, plots, and metric cards)*

### Mohr's Circle Visualization
*(Add screenshot of the Mohr's Circle plot with labeled points)*

### Animation Preview
*(Add screenshot or GIF of the rendered Manim animation)*

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| [**Streamlit**](https://streamlit.io) | Web framework for the interactive UI |
| [**Manim**](https://www.manim.community/) | Mathematical animation engine |
| [**Plotly**](https://plotly.com/python/) | Interactive plotting library |
| [**NumPy**](https://numpy.org/) | Numerical computations |
| **CSS3** | Custom styling and theming |

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions
- Add 3D stress transformation (not just plane stress)
- Implement strain transformation equations
- Add more animation scenes
- Create export functionality (PDF reports)
- Add unit tests

---

## 👨‍💻 Author

**Hemant Nagar**  
Student ID: 2024UCS0093  
Solid Mechanics Assignment

📧 Email: your.email@example.com  
🔗 GitHub: [@yourusername](https://github.com/yourusername)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Inspired by classical solid mechanics textbooks (Timoshenko, Gere)
- Built for educational purposes as part of a solid mechanics course
- Thanks to the Streamlit and Manim communities for excellent documentation

---

## 📚 Further Reading

- [Beer & Johnston - Mechanics of Materials](https://www.mheducation.com/)
- [Mohr's Circle Tutorial](https://mechanicalc.com/reference/mohrs-circle)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Manim Community Guide](https://docs.manim.community/)

---

<div align="center">

**⭐ Star this repo if you find it helpful!**

Made with ❤️ using Python

</div>
