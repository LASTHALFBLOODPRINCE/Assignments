"""
Manim animation for Stress Transformation Equation:
σx' = (σx + σy)/2 + (σx - σy)/2 * cos(2θ) + τxy * sin(2θ)

Run with: manim -pql stress_animation.py StressTransformation
"""

from manim import *
import numpy as np


class StressTransformation(Scene):
    # ── configurable parameters ──────────────────────────────────────────────
    CONFIG_PARAMS = dict(
        sigma_x=80,   # MPa
        sigma_y=40,   # MPa
        tau_xy=20,    # MPa
        theta_deg=30, # degrees
    )

    def construct(self):
        p = self.CONFIG_PARAMS
        sigma_x  = p["sigma_x"]
        sigma_y  = p["sigma_y"]
        tau_xy   = p["tau_xy"]
        theta    = np.radians(p["theta_deg"])

        # ── background ───────────────────────────────────────────────────────
        self.camera.background_color = "#0d1117"

        # ── title ────────────────────────────────────────────────────────────
        title = Text(
            "Stress Transformation", font="Courier New", font_size=32,
            color="#58a6ff"
        ).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=1)

        # ── variable readout (upper-right corner) ────────────────────────────
        var_bg = RoundedRectangle(
            corner_radius=0.15, width=3.6, height=2.5,
            fill_color="#161b22", fill_opacity=0.95,
            stroke_color="#30363d", stroke_width=1.5
        ).to_corner(UR, buff=0.25)

        var_label = Text("Variables", font="Courier New", font_size=18,
                         color="#8b949e").next_to(var_bg.get_top(), DOWN, buff=0.18)

        def make_var_line(name, value, unit, color):
            return Text(f"{name} = {value:+.1f} {unit}",
                        font="Courier New", font_size=16, color=color)

        # Static lines for σx, σy, τxy — these never change
        static_lines = VGroup(
            make_var_line("σx ", sigma_x, "MPa", "#f78166"),
            make_var_line("σy ", sigma_y, "MPa", "#79c0ff"),
            make_var_line("τxy", tau_xy,  "MPa", "#56d364"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(var_bg).shift(UP * 0.35)

        # θ line anchor — positioned below static_lines, updated dynamically later
        theta_anchor = static_lines.get_bottom() + DOWN * 0.28

        # Placeholder θ line shown before sweep starts
        theta_static = make_var_line("θ  ", p["theta_deg"], "°", "#e3b341") \
            .move_to(theta_anchor)

        self.play(FadeIn(var_bg), Write(var_label),
                  *[Write(l) for l in static_lines], Write(theta_static),
                  run_time=1)

        # ── equation display ─────────────────────────────────────────────────
        eq = MathTex(
            r"\sigma_{x'} = \frac{\sigma_x + \sigma_y}{2}"
            r"+ \frac{\sigma_x - \sigma_y}{2}\cos 2\theta"
            r"+ \tau_{xy}\sin 2\theta",
            font_size=34, color=WHITE
        ).to_edge(LEFT, buff=0.5).shift(UP * 1.8)
        self.play(Write(eq), run_time=2)

        # ── compute result ───────────────────────────────────────────────────
        avg   = (sigma_x + sigma_y) / 2
        diff  = (sigma_x - sigma_y) / 2

        # ValueTracker defined early so always_redraw can reference it
        sweep_tracker = ValueTracker(p["theta_deg"])

        def sx_prime_fn(theta_deg):
            th = np.radians(theta_deg)
            return avg + diff * np.cos(2*th) + tau_xy * np.sin(2*th)

        result_tex = always_redraw(lambda: MathTex(
            rf"\sigma_{{x'}} = {sx_prime_fn(sweep_tracker.get_value()):.2f}"
            r"\text{ MPa}",
            font_size=36, color="#f1c40f"
        ).next_to(eq, DOWN, buff=0.4).align_to(eq, LEFT))

        # Live θ label in the corner variable box
        theta_live = always_redraw(lambda: Text(
            f"θ   = {sweep_tracker.get_value():+.1f} °",
            font="Courier New", font_size=16, color="#e3b341"
        ).move_to(theta_anchor))

        self.add(result_tex, theta_live)
        self.remove(theta_static)
        self.play(Write(result_tex), run_time=1)

        # ── polar / rose plot: σx' vs θ ───────────────────────────────────────
        axes = Axes(
            x_range=[-180, 180, 45],
            y_range=[min(avg - abs(diff) - abs(tau_xy), 0) - 10,
                     max(avg + abs(diff) + abs(tau_xy), 0) + 10, 20],
            x_length=7, y_length=3.5,
            axis_config={"color": "#484f58", "stroke_width": 1.5},
            x_axis_config={"include_ticks": True,
                           "numbers_to_include": [-180, -90, 0, 90, 180]},
            y_axis_config={"include_ticks": True},
            tips=False,
        ).to_edge(LEFT, buff=0.5).shift(DOWN * 1.5)

        x_label = axes.get_x_axis_label(
            Text("θ  (degrees)", font="Courier New", font_size=15, color="#8b949e"),
            direction=DOWN, buff=0.25
        )
        y_label = axes.get_y_axis_label(
            Text("σx' (MPa)", font="Courier New", font_size=15, color="#8b949e"),
            direction=LEFT, buff=0.3
        ).rotate(PI/2)

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1)

        # plot curve
        curve = axes.plot(
            sx_prime_fn, x_range=[-180, 180], color="#58a6ff", stroke_width=2.5
        )
        self.play(Create(curve), run_time=2.5)

        # ── moving dot + label — always_redraw so they track sweep_tracker ──────
        y_min = min(avg - abs(diff) - abs(tau_xy), 0) - 10

        dot = always_redraw(lambda: Dot(
            axes.c2p(sweep_tracker.get_value(),
                     sx_prime_fn(sweep_tracker.get_value())),
            color="#f1c40f", radius=0.12
        ))
        dot_label = always_redraw(lambda: MathTex(
            rf"\theta = {sweep_tracker.get_value():.1f}°",
            font_size=20, color="#f1c40f"
        ).next_to(dot, UR, buff=0.1))

        # drop lines also track the dot
        h_line = always_redraw(lambda: DashedLine(
            axes.c2p(-180, sx_prime_fn(sweep_tracker.get_value())),
            axes.c2p(sweep_tracker.get_value(), sx_prime_fn(sweep_tracker.get_value())),
            color="#f1c40f", stroke_width=1, dash_length=0.1
        ))
        v_line = always_redraw(lambda: DashedLine(
            axes.c2p(sweep_tracker.get_value(), y_min),
            axes.c2p(sweep_tracker.get_value(), sx_prime_fn(sweep_tracker.get_value())),
            color="#f1c40f", stroke_width=1, dash_length=0.1
        ))

        self.play(FadeIn(dot), Write(dot_label), run_time=0.8)
        self.play(Create(h_line), Create(v_line), run_time=0.6)

        # ── animate θ sweep ───────────────────────────────────────────────────
        # sweep_tracker already defined above — just animate it
        self.play(
            sweep_tracker.animate.set_value(180),
            run_time=3, rate_func=linear
        )
        self.play(
            sweep_tracker.animate.set_value(-180),
            run_time=3, rate_func=linear
        )
        self.play(
            sweep_tracker.animate.set_value(p["theta_deg"]),
            run_time=1.5, rate_func=smooth
        )

        self.wait(1.5)


# ── variant: parametric sweep scene ──────────────────────────────────────────
class StressPolarPlot(Scene):
    """Mohr's Circle visualization companion."""

    CONFIG_PARAMS = dict(sigma_x=80, sigma_y=40, tau_xy=20)

    def construct(self):
        p = self.CONFIG_PARAMS
        self.camera.background_color = "#0d1117"

        sigma_x = p["sigma_x"]
        sigma_y = p["sigma_y"]
        tau_xy  = p["tau_xy"]

        avg  = (sigma_x + sigma_y) / 2
        R    = np.sqrt(((sigma_x - sigma_y)/2)**2 + tau_xy**2)

        title = Text("Mohr's Circle", font="Courier New",
                     font_size=34, color="#58a6ff").to_edge(UP, buff=0.3)
        self.play(Write(title))

        # variable corner box
        var_bg = RoundedRectangle(
            corner_radius=0.15, width=3.6, height=1.9,
            fill_color="#161b22", fill_opacity=0.95,
            stroke_color="#30363d", stroke_width=1.5
        ).to_corner(UR, buff=0.25)

        lines = VGroup(
            Text(f"σx  = {sigma_x:+.1f} MPa", font="Courier New", font_size=16, color="#f78166"),
            Text(f"σy  = {sigma_y:+.1f} MPa", font="Courier New", font_size=16, color="#79c0ff"),
            Text(f"τxy = {tau_xy:+.1f} MPa",  font="Courier New", font_size=16, color="#56d364"),
            Text(f"R   = {R:.2f} MPa",         font="Courier New", font_size=16, color="#e3b341"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(var_bg)

        self.play(FadeIn(var_bg), *[Write(l) for l in lines])

        # axes
        lim = avg + R + 15
        axes = Axes(
            x_range=[avg - R - 15, lim, 20],
            y_range=[-(R + 15), R + 15, 20],
            x_length=7, y_length=5,
            axis_config={"color": "#484f58"},
            tips=False,
        ).shift(LEFT * 1 + DOWN * 0.5)

        x_label = axes.get_x_axis_label(
            Text("σ (MPa)", font="Courier New", font_size=15, color="#8b949e"),
            direction=DOWN, buff=0.3
        )
        y_label = axes.get_y_axis_label(
            Text("τ (MPa)", font="Courier New", font_size=15, color="#8b949e"),
            direction=LEFT, buff=0.3
        ).rotate(PI/2)

        self.play(Create(axes), Write(x_label), Write(y_label))

        # Mohr's circle
        center_pt = axes.c2p(avg, 0)
        # radius in scene units
        r_scene = axes.c2p(avg + R, 0)[0] - center_pt[0]

        circle = Circle(radius=r_scene, color="#58a6ff", stroke_width=2.5)
        circle.move_to(center_pt)

        self.play(Create(circle), run_time=2)

        # point A (sigma_x, tau_xy)
        ptA = Dot(axes.c2p(sigma_x, tau_xy), color="#f78166", radius=0.1)
        ptA_lbl = Text("A(σx, τxy)", font="Courier New",
                       font_size=14, color="#f78166").next_to(ptA, UR, buff=0.08)

        # point B (sigma_y, -tau_xy)
        ptB = Dot(axes.c2p(sigma_y, -tau_xy), color="#79c0ff", radius=0.1)
        ptB_lbl = Text("B(σy, -τxy)", font="Courier New",
                       font_size=14, color="#79c0ff").next_to(ptB, DL, buff=0.08)

        diameter = Line(axes.c2p(sigma_x, tau_xy),
                        axes.c2p(sigma_y, -tau_xy),
                        color="#30363d", stroke_width=1.5)

        self.play(Create(diameter), FadeIn(ptA, ptB),
                  Write(ptA_lbl), Write(ptB_lbl))

        # center dot
        ctr = Dot(axes.c2p(avg, 0), color="#e3b341", radius=0.08)
        ctr_lbl = MathTex(rf"C = {avg:.0f}", font_size=20,
                          color="#e3b341").next_to(ctr, DOWN, buff=0.15)
        self.play(FadeIn(ctr), Write(ctr_lbl))

        # principal stresses
        sig1 = avg + R
        sig2 = avg - R
        p1 = Dot(axes.c2p(sig1, 0), color="#56d364", radius=0.1)
        p2 = Dot(axes.c2p(sig2, 0), color="#f1c40f", radius=0.1)
        p1_lbl = Text(f"σ1={sig1:.1f}", font="Courier New",
                      font_size=14, color="#56d364").next_to(p1, UR, buff=0.08)
        p2_lbl = Text(f"σ2={sig2:.1f}", font="Courier New",
                      font_size=14, color="#f1c40f").next_to(p2, UL, buff=0.08)

        self.play(FadeIn(p1, p2), Write(p1_lbl), Write(p2_lbl))
        self.wait(2)