
"""

Manim animation for Stress Transformation Equation:

σx' = (σx + σy)/2 + (σx - σy)/2 * cos(2θ) + τxy * sin(2θ)



Run with: manim -pql stress_animation.py StressTransformation

"""
from manim import *
import numpy as np

# Global styling configuration
BG_COLOR = "#0d1117"
STRESS_X_COLOR = "#f78166" 
STRESS_Y_COLOR = "#79c0ff" 
TAU_COLOR = "#56d364"      
THETA_COLOR = "#e3b341"    
RESULT_COLOR = "#f1c40f"   

class StressTransformation(Scene):
    params = {
        "sigma_x": 80,
        "sigma_y": 40,
        "tau_xy": 20,
        "theta_deg": 30,
    }

    def construct(self):
        p = self.params
        sigma_x, sigma_y, tau_xy = p["sigma_x"], p["sigma_y"], p["tau_xy"]
        avg = (sigma_x + sigma_y) / 2
        diff = (sigma_x - sigma_y) / 2

        self.camera.background_color = BG_COLOR

        # --- Header ---
        title = Text("Stress Transformation", font="Courier New", font_size=32, color="#58a6ff").to_edge(UP, buff=0.3)
        self.play(Write(title))

        # --- Variable Dashboard ---
        var_bg = RoundedRectangle(
            corner_radius=0.15, width=4.0, height=2.6, 
            fill_color="#161b22", fill_opacity=0.95, 
            stroke_color="#30363d"
        ).to_corner(UR, buff=0.25)
        
        static_lines = VGroup(
            Text(f"σx  = {sigma_x:+.1f} MPa", font="Courier New", font_size=16, color=STRESS_X_COLOR),
            Text(f"σy  = {sigma_y:+.1f} MPa", font="Courier New", font_size=16, color=STRESS_Y_COLOR),
            Text(f"τxy = {tau_xy:+.1f} MPa", font="Courier New", font_size=16, color=TAU_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(var_bg.get_center() + UP * 0.35)

        self.play(FadeIn(var_bg), Write(static_lines))

        # --- Transformation Equation ---
        eq = MathTex(
            r"\sigma_{x'} = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta",
            font_size=30, color=WHITE
        ).to_edge(LEFT, buff=0.5).shift(UP * 2)
        self.play(Write(eq))

        # --- Dynamic Logic ---
        sweep_tracker = ValueTracker(p["theta_deg"])

        def get_sx_prime(theta_deg):
            th = np.radians(theta_deg)
            return avg + diff * np.cos(2*th) + tau_xy * np.sin(2*th)

        result_tex = always_redraw(lambda: MathTex(
            rf"\sigma_{{x'}} = {get_sx_prime(sweep_tracker.get_value()):.2f} \text{{ MPa}}",
            font_size=36, color=RESULT_COLOR
        ).next_to(eq, DOWN, buff=0.5).align_to(eq, LEFT))

        theta_live = always_redraw(lambda: Text(
            f"θ   = {sweep_tracker.get_value():+.1f}°",
            font="Courier New", font_size=16, color=THETA_COLOR
        ).next_to(static_lines, DOWN, aligned_edge=LEFT, buff=0.2))

        self.add(theta_live)
        self.play(FadeIn(result_tex))

        # --- Graphing ---
        axes = Axes(
            x_range=[-180, 180, 90],
            y_range=[0, 120, 20],
            x_length=7, y_length=3.5,
            axis_config={"color": "#484f58", "include_tip": False},
            x_axis_config={"numbers_to_include": [-180, -90, 0, 90, 180]},
        ).to_edge(LEFT, buff=0.5).shift(DOWN * 1.2)
        
        labels = axes.get_axis_labels(
            x_label=Text("θ", font_size=16, color="#8b949e"), 
            y_label=Text("σx'", font_size=16, color="#8b949e")
        )

        curve = axes.plot(lambda x: get_sx_prime(x), x_range=[-180, 180], color="#58a6ff", stroke_width=3)
        
        self.play(Create(axes), Create(labels))
        self.play(Create(curve), run_time=2)

        # --- Indicator Dot & Tracker Line ---
        dot = always_redraw(lambda: Dot(
            axes.c2p(sweep_tracker.get_value(), get_sx_prime(sweep_tracker.get_value())),
            color=RESULT_COLOR, radius=0.08
        ))
        
        # FIX: Changed get_vertical_line to a manual Line to avoid the stroke_opacity error
        v_line = always_redraw(lambda: Line(
            start=axes.c2p(sweep_tracker.get_value(), 0),
            end=axes.c2p(sweep_tracker.get_value(), get_sx_prime(sweep_tracker.get_value())),
            color=RESULT_COLOR, 
            stroke_width=2
        ).set_opacity(0.6))

        self.add(v_line, dot)

        # --- Final Animation Sequence ---
        self.play(sweep_tracker.animate.set_value(180), run_time=4, rate_func=linear)
        self.play(sweep_tracker.animate.set_value(-180), run_time=6, rate_func=linear)
        self.play(sweep_tracker.animate.set_value(p["theta_deg"]), run_time=2)
        self.wait(3)

class StressPolarPlot(Scene):
    params = {"sigma_x": 80, "sigma_y": 40, "tau_xy": 20}

    def construct(self):
        p = self.params
        self.camera.background_color = BG_COLOR
        
        s_x, s_y, t_xy = p["sigma_x"], p["sigma_y"], p["tau_xy"]
        avg = (s_x + s_y) / 2
        R = np.sqrt(((s_x - s_y)/2)**2 + t_xy**2)

        title = Text("Mohr's Circle Analysis", font="Courier New", font_size=32, color="#58a6ff").to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[avg - R - 20, avg + R + 20, 20],
            y_range=[-(R + 20), R + 20, 20],
            x_length=7, y_length=5,
            axis_config={"color": "#484f58", "include_tip": False}
        ).shift(DOWN * 0.5)
        
        self.play(Create(axes))

        center_coords = axes.c2p(avg, 0)
        edge_coords = axes.c2p(avg + R, 0)
        radius_val = edge_coords[0] - center_coords[0]

        circle = Circle(radius=radius_val, color="#58a6ff", stroke_width=2).move_to(center_coords)
        self.play(Create(circle), FadeIn(Dot(center_coords, color=THETA_COLOR)))

        ptA = Dot(axes.c2p(s_x, t_xy), color=STRESS_X_COLOR)
        ptB = Dot(axes.c2p(s_y, -t_xy), color=STRESS_Y_COLOR)
        diameter = Line(ptA.get_center(), ptB.get_center(), color="#30363d").set_opacity(0.5)

        self.play(Create(diameter), FadeIn(ptA, ptB))
        self.wait(3)