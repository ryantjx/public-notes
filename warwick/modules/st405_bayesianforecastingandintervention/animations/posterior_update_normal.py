"""
Manim animations demonstrating Bayesian posterior updating
for Normal distributions under different settings.

Layout: 20% left panel | 70% graphs | 20% right panel
"""

from manim import *
import numpy as np
from scipy import stats

# ===== SHARED PARAMETERS =====
TRUE_MEAN = 1.0
TRUE_VARIANCE = 2.0
N_OBSERVATIONS = 50
RANDOM_SEED = 42

# Layout constants (screen width ~14.2 units)
LEFT_EDGE = -7.1
RIGHT_EDGE = 7.1
TOTAL_WIDTH = RIGHT_EDGE - LEFT_EDGE

LEFT_PANEL_WIDTH = TOTAL_WIDTH * 0.20
GRAPH_WIDTH = TOTAL_WIDTH * 0.60
RIGHT_PANEL_WIDTH = TOTAL_WIDTH * 0.20

LEFT_PANEL_CENTER = LEFT_EDGE + LEFT_PANEL_WIDTH / 2
GRAPH_CENTER = LEFT_EDGE + LEFT_PANEL_WIDTH + GRAPH_WIDTH / 2
RIGHT_PANEL_CENTER = RIGHT_EDGE - RIGHT_PANEL_WIDTH / 2


class KnownMeanUnknownVariance(Scene):
    def construct(self):
        alpha_0, beta_0 = 2.0, 2.0

        np.random.seed(RANDOM_SEED)
        data = np.random.normal(TRUE_MEAN, np.sqrt(TRUE_VARIANCE), N_OBSERVATIONS)

        # ===== TITLE =====
        title = Text("Known Mean, Unknown Variance", font_size=22, weight=BOLD)
        title.to_edge(UP, buff=0.12)
        self.add(title)

        # ===== LEFT PANEL (20%) =====
        left_panel = VGroup()

        true_header = Text("True", font_size=14, weight=BOLD, color=RED)
        true_mu = MathTex(r"\mu = " + f"{TRUE_MEAN:.1f}", font_size=16, color=RED)
        true_var = MathTex(r"\sigma^2 = " + f"{TRUE_VARIANCE:.1f}", font_size=16, color=RED)

        prior_header = Text("Prior", font_size=14, weight=BOLD, color=BLUE)
        prior_dist = MathTex(r"\sigma^2 \sim \text{IG}(" + f"{alpha_0:.0f}, {beta_0:.0f})", font_size=14, color=BLUE)

        like_header = Text("Likelihood", font_size=14, weight=BOLD)
        like_dist = MathTex(r"X_i \sim \mathcal{N}(\mu, \sigma^2)", font_size=14)

        left_panel.add(true_header, true_mu, true_var, prior_header, prior_dist, like_header, like_dist)
        left_panel.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        left_panel.move_to([LEFT_PANEL_CENTER, 0, 0])
        self.add(left_panel)

        # ===== MIDDLE: GRAPHS (70%) =====
        graph_x = GRAPH_CENTER
        graph_width = GRAPH_WIDTH - 0.4

        # Top: Sampling chart
        sample_title = Text("Observed Samples", font_size=14, weight=BOLD)
        sample_title.move_to([graph_x, 3.3, 0])
        self.add(sample_title)

        sample_axes = Axes(
            x_range=[0, N_OBSERVATIONS + 1, 10],
            y_range=[-4, 6, 2],
            x_length=graph_width,
            y_length=1.3,
            axis_config={"include_numbers": True, "font_size": 16},
            tips=False
        )
        sample_axes.move_to([graph_x, 2.5, 0])

        sample_x_label = MathTex(r"n", font_size=18)
        sample_x_label.next_to(sample_axes.get_x_axis(), RIGHT, buff=0.08)
        sample_y_label = MathTex(r"x_i", font_size=18)
        sample_y_label.next_to(sample_axes.get_y_axis(), UP, buff=0.08)

        true_mean_line = sample_axes.plot(
            lambda _: TRUE_MEAN, x_range=[0, N_OBSERVATIONS + 1], color=RED, stroke_width=1.5
        )
        self.add(sample_axes, sample_x_label, sample_y_label, true_mean_line)

        # Bottom: Distribution chart
        dist_title = Text("Posterior Distribution", font_size=14, weight=BOLD)
        dist_title.move_to([graph_x, 1.4, 0])
        self.add(dist_title)

        dist_axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 2.0, 0.5],
            x_length=graph_width,
            y_length=3.6,
            axis_config={"include_numbers": True, "font_size": 18},
            tips=False
        )
        dist_axes.move_to([graph_x, -1.2, 0])

        dist_x_label = MathTex(r"\sigma^2", font_size=20)
        dist_x_label.next_to(dist_axes.get_x_axis(), RIGHT, buff=0.08)
        dist_y_label = MathTex(r"p(\sigma^2|X)", font_size=18)
        dist_y_label.next_to(dist_axes.get_y_axis(), UP, buff=0.08)

        true_var_line = dist_axes.get_vertical_line(
            dist_axes.c2p(TRUE_VARIANCE, 1.8), color=RED, line_func=DashedLine
        )
        self.add(dist_axes, dist_x_label, dist_y_label, true_var_line)

        def get_curve(alpha, beta, color):
            return dist_axes.plot(
                lambda x: stats.invgamma.pdf(x, a=alpha, scale=beta) if x > 0 else 0,
                x_range=[0.01, 4.9, 0.02], color=color
            )

        # Prior curve (BLUE, stays visible)
        prior_curve = get_curve(alpha_0, beta_0, BLUE)
        prior_curve.set_stroke(opacity=0.5, width=3)
        prior_label = Text("Prior", font_size=11, color=BLUE)
        prior_label.move_to(dist_axes.c2p(3.8, 0.45))
        self.add(prior_curve, prior_label)

        # Posterior curve (GREEN, updates)
        post_curve = get_curve(alpha_0, beta_0, GREEN)
        post_curve.set_stroke(width=2.5)
        post_label = Text("Posterior", font_size=11, color=GREEN)
        post_label.move_to(dist_axes.c2p(2.5, 1.4))
        self.add(post_curve, post_label)

        # ===== RIGHT PANEL (20%) =====
        right_panel_x = RIGHT_PANEL_CENTER

        post_header = Text("Posterior", font_size=14, weight=BOLD, color=GREEN)
        post_header.move_to([right_panel_x, 2.0, 0])

        alpha_text = MathTex(r"\alpha_n = " + f"{alpha_0:.1f}", font_size=14)
        beta_text = MathTex(r"\beta_n = " + f"{beta_0:.1f}", font_size=14)
        mean_text = MathTex(r"\mathbb{E}[\sigma^2] = " + f"{beta_0/(alpha_0-1):.2f}", font_size=14)
        n_text = MathTex(r"n = 0", font_size=14)

        alpha_text.move_to([right_panel_x, 1.4, 0])
        beta_text.move_to([right_panel_x, 0.9, 0])
        mean_text.move_to([right_panel_x, 0.4, 0])
        n_text.move_to([right_panel_x, -0.1, 0])

        self.add(post_header, alpha_text, beta_text, mean_text, n_text)

        # Sample list header
        sample_header = Text("Samples", font_size=12, weight=BOLD)
        sample_header.move_to([right_panel_x, -0.7, 0])
        self.add(sample_header)

        sample_texts = VGroup()
        max_visible = 8

        # Update loop
        sum_sq = 0
        for i, x_i in enumerate(data):
            sum_sq += (x_i - TRUE_MEAN) ** 2
            curr_alpha = alpha_0 + (i + 1) / 2
            curr_beta = beta_0 + sum_sq / 2
            post_mean = curr_beta / (curr_alpha - 1)

            color = interpolate_color(BLUE, GREEN, (i + 1) / N_OBSERVATIONS)
            dot = Dot(sample_axes.c2p(i + 1, x_i), color=color, radius=0.02)

            new_curve = get_curve(curr_alpha, curr_beta, GREEN)
            new_curve.set_stroke(width=2.5)

            new_alpha = MathTex(r"\alpha_n = " + f"{curr_alpha:.1f}", font_size=14).move_to([right_panel_x, 1.4, 0])
            new_beta = MathTex(r"\beta_n = " + f"{curr_beta:.1f}", font_size=14).move_to([right_panel_x, 0.9, 0])
            new_mean = MathTex(r"\mathbb{E}[\sigma^2] = " + f"{post_mean:.2f}", font_size=14).move_to([right_panel_x, 0.4, 0])
            new_n = MathTex(r"n = " + f"{i+1}", font_size=14).move_to([right_panel_x, -0.1, 0])

            # Sample label
            sample_label = MathTex(f"x_{{{i+1}}}={x_i:.2f}", font_size=10, color=color)
            list_idx = min(i, max_visible - 1)
            sample_label.move_to([right_panel_x, -1.1 - list_idx * 0.35, 0])

            anims = [
                FadeIn(dot),
                Transform(post_curve, new_curve),
                Transform(alpha_text, new_alpha),
                Transform(beta_text, new_beta),
                Transform(mean_text, new_mean),
                Transform(n_text, new_n),
            ]

            if i < max_visible:
                anims.append(FadeIn(sample_label))
                sample_texts.add(sample_label)
            else:
                for j, txt in enumerate(sample_texts):
                    if j == 0:
                        anims.append(FadeOut(txt, shift=UP * 0.35))
                    else:
                        anims.append(txt.animate.shift(UP * 0.35))
                anims.append(FadeIn(sample_label))
                sample_texts = VGroup(*list(sample_texts)[1:])
                sample_texts.add(sample_label)

            self.play(*anims, run_time=0.3)

        self.wait(1)


class KnownVarianceUnknownMean(Scene):
    def construct(self):
        mu_0, tau_0_sq = 0.0, 4.0

        np.random.seed(RANDOM_SEED)
        data = np.random.normal(TRUE_MEAN, np.sqrt(TRUE_VARIANCE), N_OBSERVATIONS)

        # ===== TITLE =====
        title = Text("Known Variance, Unknown Mean", font_size=22, weight=BOLD)
        title.to_edge(UP, buff=0.12)
        self.add(title)

        # ===== LEFT PANEL (20%) =====
        left_panel = VGroup()

        true_header = Text("True", font_size=14, weight=BOLD, color=RED)
        true_mu = MathTex(r"\mu = " + f"{TRUE_MEAN:.1f}", font_size=16, color=RED)
        true_var = MathTex(r"\sigma^2 = " + f"{TRUE_VARIANCE:.1f}", font_size=16, color=RED)

        prior_header = Text("Prior", font_size=14, weight=BOLD, color=BLUE)
        prior_dist = MathTex(r"\mu \sim \mathcal{N}(" + f"{mu_0:.0f}, {tau_0_sq:.0f})", font_size=14, color=BLUE)

        like_header = Text("Likelihood", font_size=14, weight=BOLD)
        like_dist = MathTex(r"X_i \sim \mathcal{N}(\mu, \sigma^2)", font_size=14)

        left_panel.add(true_header, true_mu, true_var, prior_header, prior_dist, like_header, like_dist)
        left_panel.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        left_panel.move_to([LEFT_PANEL_CENTER, 0, 0])
        self.add(left_panel)

        # ===== MIDDLE: GRAPHS (70%) =====
        graph_x = GRAPH_CENTER
        graph_width = GRAPH_WIDTH - 0.4

        # Top: Sampling chart
        sample_title = Text("Observed Samples", font_size=14, weight=BOLD)
        sample_title.move_to([graph_x, 3.3, 0])
        self.add(sample_title)

        sample_axes = Axes(
            x_range=[0, N_OBSERVATIONS + 1, 10],
            y_range=[-4, 6, 2],
            x_length=graph_width,
            y_length=1.3,
            axis_config={"include_numbers": True, "font_size": 16},
            tips=False
        )
        sample_axes.move_to([graph_x, 2.5, 0])

        sample_x_label = MathTex(r"n", font_size=18)
        sample_x_label.next_to(sample_axes.get_x_axis(), RIGHT, buff=0.08)
        sample_y_label = MathTex(r"x_i", font_size=18)
        sample_y_label.next_to(sample_axes.get_y_axis(), UP, buff=0.08)

        true_mean_line = sample_axes.plot(
            lambda _: TRUE_MEAN, x_range=[0, N_OBSERVATIONS + 1], color=RED, stroke_width=1.5
        )
        self.add(sample_axes, sample_x_label, sample_y_label, true_mean_line)

        # Bottom: Distribution chart
        dist_title = Text("Posterior Distribution", font_size=14, weight=BOLD)
        dist_title.move_to([graph_x, 1.4, 0])
        self.add(dist_title)

        dist_axes = Axes(
            x_range=[-4, 6, 1],
            y_range=[0, 3.0, 1.0],
            x_length=graph_width,
            y_length=3.6,
            axis_config={"include_numbers": True, "font_size": 18},
            tips=False
        )
        dist_axes.move_to([graph_x, -1.2, 0])

        dist_x_label = MathTex(r"\mu", font_size=20)
        dist_x_label.next_to(dist_axes.get_x_axis(), RIGHT, buff=0.08)
        dist_y_label = MathTex(r"p(\mu|X)", font_size=18)
        dist_y_label.next_to(dist_axes.get_y_axis(), UP, buff=0.08)

        true_mu_line = dist_axes.get_vertical_line(
            dist_axes.c2p(TRUE_MEAN, 2.5), color=RED, line_func=DashedLine
        )
        self.add(dist_axes, dist_x_label, dist_y_label, true_mu_line)

        def get_curve(mu, var, color):
            return dist_axes.plot(
                lambda x: stats.norm.pdf(x, loc=mu, scale=np.sqrt(var)),
                x_range=[-3.9, 5.9, 0.02], color=color
            )

        # Prior curve (BLUE)
        prior_curve = get_curve(mu_0, tau_0_sq, BLUE)
        prior_curve.set_stroke(opacity=0.5, width=3)
        prior_label = Text("Prior", font_size=11, color=BLUE)
        prior_label.move_to(dist_axes.c2p(-2.5, 0.25))
        self.add(prior_curve, prior_label)

        # Posterior curve (GREEN)
        post_curve = get_curve(mu_0, tau_0_sq, GREEN)
        post_curve.set_stroke(width=2.5)
        post_label = Text("Posterior", font_size=11, color=GREEN)
        post_label.move_to(dist_axes.c2p(2.5, 2.0))
        self.add(post_curve, post_label)

        # ===== RIGHT PANEL (20%) =====
        right_panel_x = RIGHT_PANEL_CENTER

        post_header = Text("Posterior", font_size=14, weight=BOLD, color=GREEN)
        post_header.move_to([right_panel_x, 2.0, 0])

        mu_text = MathTex(r"\mu_n = " + f"{mu_0:.2f}", font_size=14)
        tau_text = MathTex(r"\tau_n^2 = " + f"{tau_0_sq:.2f}", font_size=14)
        n_text = MathTex(r"n = 0", font_size=14)

        mu_text.move_to([right_panel_x, 1.4, 0])
        tau_text.move_to([right_panel_x, 0.9, 0])
        n_text.move_to([right_panel_x, 0.4, 0])

        self.add(post_header, mu_text, tau_text, n_text)

        # Sample list header
        sample_header = Text("Samples", font_size=12, weight=BOLD)
        sample_header.move_to([right_panel_x, -0.2, 0])
        self.add(sample_header)

        sample_texts = VGroup()
        max_visible = 8

        # Update loop
        sum_x = 0
        for i, x_i in enumerate(data):
            sum_x += x_i
            n = i + 1
            curr_tau_sq = 1.0 / (1.0 / tau_0_sq + n / TRUE_VARIANCE)
            curr_mu = curr_tau_sq * (mu_0 / tau_0_sq + sum_x / TRUE_VARIANCE)

            color = interpolate_color(BLUE, GREEN, n / N_OBSERVATIONS)
            dot = Dot(sample_axes.c2p(n, x_i), color=color, radius=0.02)

            new_curve = get_curve(curr_mu, curr_tau_sq, GREEN)
            new_curve.set_stroke(width=2.5)

            new_mu = MathTex(r"\mu_n = " + f"{curr_mu:.2f}", font_size=14).move_to([right_panel_x, 1.4, 0])
            new_tau = MathTex(r"\tau_n^2 = " + f"{curr_tau_sq:.3f}", font_size=14).move_to([right_panel_x, 0.9, 0])
            new_n = MathTex(r"n = " + f"{n}", font_size=14).move_to([right_panel_x, 0.4, 0])

            # Sample label
            sample_label = MathTex(f"x_{{{n}}}={x_i:.2f}", font_size=10, color=color)
            list_idx = min(i, max_visible - 1)
            sample_label.move_to([right_panel_x, -0.6 - list_idx * 0.35, 0])

            anims = [
                FadeIn(dot),
                Transform(post_curve, new_curve),
                Transform(mu_text, new_mu),
                Transform(tau_text, new_tau),
                Transform(n_text, new_n),
            ]

            if i < max_visible:
                anims.append(FadeIn(sample_label))
                sample_texts.add(sample_label)
            else:
                for j, txt in enumerate(sample_texts):
                    if j == 0:
                        anims.append(FadeOut(txt, shift=UP * 0.35))
                    else:
                        anims.append(txt.animate.shift(UP * 0.35))
                anims.append(FadeIn(sample_label))
                sample_texts = VGroup(*list(sample_texts)[1:])
                sample_texts.add(sample_label)

            self.play(*anims, run_time=0.3)

        self.wait(1)


class UnknownMeanUnknownVariance(Scene):
    def construct(self):
        mu_0, nu_0, alpha_0, beta_0 = 0.0, 1.0, 2.0, 2.0

        np.random.seed(RANDOM_SEED)
        data = np.random.normal(TRUE_MEAN, np.sqrt(TRUE_VARIANCE), N_OBSERVATIONS)

        # ===== TITLE =====
        title = Text("Unknown Mean, Unknown Variance", font_size=22, weight=BOLD)
        title.to_edge(UP, buff=0.12)
        self.add(title)

        # ===== LEFT PANEL (20%) =====
        left_panel = VGroup()

        true_header = Text("True", font_size=14, weight=BOLD, color=RED)
        true_params = MathTex(r"\mu=" + f"{TRUE_MEAN:.1f}" + r", \sigma^2=" + f"{TRUE_VARIANCE:.1f}", font_size=14, color=RED)

        prior_header = Text("Prior (NIG)", font_size=14, weight=BOLD, color=BLUE)
        prior_dist = MathTex(r"(" + f"{mu_0:.0f},{nu_0:.0f},{alpha_0:.0f},{beta_0:.0f})", font_size=14, color=BLUE)

        like_header = Text("Likelihood", font_size=14, weight=BOLD)
        like_dist = MathTex(r"X_i \sim \mathcal{N}(\mu, \sigma^2)", font_size=12)

        left_panel.add(true_header, true_params, prior_header, prior_dist, like_header, like_dist)
        left_panel.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        left_panel.move_to([LEFT_PANEL_CENTER, 0.3, 0])
        self.add(left_panel)

        # ===== MIDDLE: GRAPHS (70%) =====
        graph_x = GRAPH_CENTER
        graph_width = GRAPH_WIDTH - 0.4

        # Top: Sampling chart
        sample_title = Text("Observed Samples", font_size=14, weight=BOLD)
        sample_title.move_to([graph_x, 3.3, 0])
        self.add(sample_title)

        sample_axes = Axes(
            x_range=[0, N_OBSERVATIONS + 1, 10],
            y_range=[-4, 6, 2],
            x_length=graph_width,
            y_length=1.2,
            axis_config={"include_numbers": True, "font_size": 16},
            tips=False
        )
        sample_axes.move_to([graph_x, 2.6, 0])

        sample_x_label = MathTex(r"n", font_size=18)
        sample_x_label.next_to(sample_axes.get_x_axis(), RIGHT, buff=0.08)
        sample_y_label = MathTex(r"x_i", font_size=18)
        sample_y_label.next_to(sample_axes.get_y_axis(), UP, buff=0.08)

        true_mean_line = sample_axes.plot(
            lambda _: TRUE_MEAN, x_range=[0, N_OBSERVATIONS + 1], color=RED, stroke_width=1.5
        )
        self.add(sample_axes, sample_x_label, sample_y_label, true_mean_line)

        # Bottom: Contour plot
        dist_title = Text("Joint Posterior Distribution", font_size=14, weight=BOLD)
        dist_title.move_to([graph_x, 1.5, 0])
        self.add(dist_title)

        contour_axes = Axes(
            x_range=[-1, 3, 0.5],
            y_range=[0, 5, 1],
            x_length=graph_width,
            y_length=3.9,
            axis_config={"include_numbers": True, "font_size": 18},
            tips=False
        )
        contour_axes.move_to([graph_x, -1.2, 0])

        x_label = MathTex(r"\mu", font_size=20).next_to(contour_axes.get_x_axis(), RIGHT, buff=0.08)
        y_label = MathTex(r"\sigma^2", font_size=20).next_to(contour_axes.get_y_axis(), UP, buff=0.08)

        # True point
        true_dot = Dot(contour_axes.c2p(TRUE_MEAN, TRUE_VARIANCE), color=RED, radius=0.08)
        true_dot_label = MathTex(r"(\mu, \sigma^2)_{\text{true}}", font_size=10, color=RED)
        true_dot_label.next_to(true_dot, UR, buff=0.05)
        self.add(contour_axes, x_label, y_label, true_dot, true_dot_label)

        # Contour parameters - more levels for smoother appearance
        res = 80
        mu_vals = np.linspace(-1, 3, res)
        var_vals = np.linspace(0.1, 5, res)
        contour_levels = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

        def nig_pdf(mu, var, mu_n, nu_n, alpha_n, beta_n):
            if var <= 0:
                return 0
            ig = stats.invgamma.pdf(var, a=alpha_n, scale=beta_n)
            normal = stats.norm.pdf(mu, loc=mu_n, scale=np.sqrt(var / nu_n))
            return ig * normal

        def create_contours(mu_n, nu_n, alpha_n, beta_n, base_color, is_prior=False):
            # Compute PDF on grid
            MU, VAR = np.meshgrid(mu_vals, var_vals)
            Z = np.zeros_like(MU)
            for i in range(res):
                for j in range(res):
                    Z[i, j] = nig_pdf(MU[i, j], VAR[i, j], mu_n, nu_n, alpha_n, beta_n)
            Z = Z / Z.max() if Z.max() > 0 else Z

            contours = VGroup()
            import matplotlib.pyplot as plt

            # Extract contour lines using matplotlib
            fig, ax = plt.subplots()
            cs = ax.contour(MU, VAR, Z, levels=contour_levels)

            # Get all paths for each level using allsegs (works in newer matplotlib)
            for idx, level in enumerate(contour_levels):
                # Alpha decreases with distance from peak (higher levels = closer to peak = higher alpha)
                alpha = 0.3 + 0.6 * level  # ranges from 0.3 to 0.9
                stroke_width = 1.0 + 2.0 * level  # ranges from 1.0 to 3.0

                # Get segments for this contour level
                segs = cs.allsegs[idx] if idx < len(cs.allsegs) else []
                for seg in segs:
                    if len(seg) > 2:
                        points = [contour_axes.c2p(p[0], p[1]) for p in seg]
                        line = VMobject()
                        line.set_points_smoothly(points)
                        line.set_stroke(color=base_color, width=stroke_width, opacity=alpha if not is_prior else alpha * 0.4)
                        contours.add(line)

            plt.close(fig)
            return contours

        # Prior contours (BLUE, faded)
        prior_contours = create_contours(mu_0, nu_0, alpha_0, beta_0, BLUE, is_prior=True)
        prior_label = Text("Prior", font_size=11, color=BLUE)
        prior_label.move_to(contour_axes.c2p(-0.5, 4.2))
        self.add(prior_contours, prior_label)

        # Posterior contours (GREEN)
        post_contours = create_contours(mu_0, nu_0, alpha_0, beta_0, GREEN, is_prior=False)
        post_label = Text("Posterior", font_size=11, color=GREEN)
        post_label.move_to(contour_axes.c2p(2.2, 4.2))
        self.add(post_contours, post_label)

        # ===== RIGHT PANEL (20%) =====
        right_panel_x = RIGHT_PANEL_CENTER

        post_header = Text("Posterior", font_size=14, weight=BOLD, color=GREEN)
        post_header.move_to([right_panel_x, 2.2, 0])

        mu_text = MathTex(r"\mu_n = " + f"{mu_0:.2f}", font_size=13)
        nu_text = MathTex(r"\nu_n = " + f"{nu_0:.1f}", font_size=13)
        alpha_text = MathTex(r"\alpha_n = " + f"{alpha_0:.1f}", font_size=13)
        beta_text = MathTex(r"\beta_n = " + f"{beta_0:.1f}", font_size=13)
        n_text = MathTex(r"n = 0", font_size=13)

        mu_text.move_to([right_panel_x, 1.7, 0])
        nu_text.move_to([right_panel_x, 1.3, 0])
        alpha_text.move_to([right_panel_x, 0.9, 0])
        beta_text.move_to([right_panel_x, 0.5, 0])
        n_text.move_to([right_panel_x, 0.1, 0])

        self.add(post_header, mu_text, nu_text, alpha_text, beta_text, n_text)

        # Sample list header
        sample_header = Text("Samples", font_size=12, weight=BOLD)
        sample_header.move_to([right_panel_x, -0.4, 0])
        self.add(sample_header)

        sample_texts = VGroup()
        max_visible = 7

        # Update loop
        for i, x_i in enumerate(data):
            n = i + 1
            x_bar = np.mean(data[:n])
            ss = np.sum((data[:n] - x_bar) ** 2)

            curr_nu = nu_0 + n
            curr_mu = (nu_0 * mu_0 + n * x_bar) / curr_nu
            curr_alpha = alpha_0 + n / 2
            curr_beta = beta_0 + 0.5 * ss + (nu_0 * n * (x_bar - mu_0) ** 2) / (2 * curr_nu)

            color = interpolate_color(BLUE, GREEN, n / N_OBSERVATIONS)
            dot = Dot(sample_axes.c2p(n, x_i), color=color, radius=0.02)

            new_contours = create_contours(curr_mu, curr_nu, curr_alpha, curr_beta, GREEN, is_prior=False)

            new_mu = MathTex(r"\mu_n = " + f"{curr_mu:.2f}", font_size=13).move_to([right_panel_x, 1.7, 0])
            new_nu = MathTex(r"\nu_n = " + f"{curr_nu:.1f}", font_size=13).move_to([right_panel_x, 1.3, 0])
            new_alpha = MathTex(r"\alpha_n = " + f"{curr_alpha:.1f}", font_size=13).move_to([right_panel_x, 0.9, 0])
            new_beta = MathTex(r"\beta_n = " + f"{curr_beta:.1f}", font_size=13).move_to([right_panel_x, 0.5, 0])
            new_n = MathTex(r"n = " + f"{n}", font_size=13).move_to([right_panel_x, 0.1, 0])

            # Sample label
            sample_label = MathTex(f"x_{{{n}}}={x_i:.2f}", font_size=10, color=color)
            list_idx = min(i, max_visible - 1)
            sample_label.move_to([right_panel_x, -0.8 - list_idx * 0.35, 0])

            anims = [
                FadeIn(dot),
                FadeOut(post_contours), FadeIn(new_contours),
                Transform(mu_text, new_mu),
                Transform(nu_text, new_nu),
                Transform(alpha_text, new_alpha),
                Transform(beta_text, new_beta),
                Transform(n_text, new_n),
            ]

            if i < max_visible:
                anims.append(FadeIn(sample_label))
                sample_texts.add(sample_label)
            else:
                for j, txt in enumerate(sample_texts):
                    if j == 0:
                        anims.append(FadeOut(txt, shift=UP * 0.35))
                    else:
                        anims.append(txt.animate.shift(UP * 0.35))
                anims.append(FadeIn(sample_label))
                sample_texts = VGroup(*list(sample_texts)[1:])
                sample_texts.add(sample_label)

            self.play(*anims, run_time=0.3)
            post_contours = new_contours

        self.wait(1)


if __name__ == "__main__":
    import subprocess
    scenes = ["KnownMeanUnknownVariance", "KnownVarianceUnknownMean", "UnknownMeanUnknownVariance"]
    for scene in scenes:
        print(f"\nRendering {scene}...")
        subprocess.run(["manim", "-pqh", __file__, scene])
