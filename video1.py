from manim import *

class TriangleFormulaAnimation(Scene):
    def construct(self):
        # Set a background color - a dark slate grey for a modern look
        self.camera.background_color = "#2c3e50"
        # Title Scene
        title = Tex("The Triangle Formula: A = abc / 4R").to_edge(UP)
        self.play(Write(title))
        self.wait(2)

        # Introduction of the triangle and circumcircle
        triangle = Polygon(
            [-2, -1, 0], [2, -1, 0], [1, 2, 0],
            color=BLUE, fill_opacity=0.5
        )
        a_label = MathTex("A").next_to(triangle.get_vertices()[1], RIGHT)
        b_label = MathTex("B").next_to(triangle.get_vertices()[0], LEFT)
        c_label = MathTex("C").next_to(triangle.get_vertices()[2], UP)
        
        self.play(Create(triangle))
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(2)

        # Part 1: Trigonometric Proof
        trig_proof_title = Tex("Part 1: Trigonometric Proof").next_to(title, DOWN*12, buff=0.5)
        self.play(Write(trig_proof_title))

        area_formula_1 = MathTex("Area = \\frac{1}{2}\overline{BC}*\overline{CA} \\sin(C)").to_edge(LEFT)
        self.play(Write(area_formula_1))
        self.wait(2)

        circumcircle = Circle.from_three_points(
            triangle.get_vertices()[0],
            triangle.get_vertices()[1],
            triangle.get_vertices()[2],
            color=YELLOW
        )
        circumcenter = circumcircle.get_center()
        circumradius = Line(circumcenter, triangle.get_vertices()[0], color=YELLOW)
        R_label = MathTex("R").next_to(circumradius.get_center(), UP)
        
        self.play(Create(circumcircle))
        self.play(Create(circumradius), Write(R_label))
        self.wait(2)

        sine_rule = MathTex("\\frac{\overline{AB}}{\\sin(C)} = 2R").next_to(area_formula_1, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(sine_rule))
        self.wait(2)

        sine_rule_rearranged = MathTex("\\sin(C) = \\frac{\overline{AB}}{2R}").move_to(sine_rule)
        self.play(Transform(sine_rule, sine_rule_rearranged))
        self.wait(2)
        
        self.play(Indicate(sine_rule))
        self.play(
            area_formula_1.animate.shift(UP*2),
            sine_rule.animate.shift(UP*2)
        )

        final_formula_trig = MathTex("Area = \\frac{1}{2}\overline{BC}*\overline{CA} \\left( \\frac{\overline{AB}}{2R} \\right)").next_to(sine_rule, DOWN, buff=0.5)
        self.play(Write(final_formula_trig))
        self.wait(2)
        
        final_formula_simplified = MathTex("Area = \\frac{abc}{4R}").move_to(final_formula_trig)
        self.play(Transform(final_formula_trig, final_formula_simplified))
        self.wait(3)

        self.play(
            FadeOut(area_formula_1),
            FadeOut(sine_rule),
            FadeOut(final_formula_trig),
            FadeOut(trig_proof_title)
        )

        # Part 2: Similarity Proof
        similarity_proof_title = Tex("Part 2: Similarity Proof").next_to(title, DOWN*12, buff=0.5)
        self.play(Write(similarity_proof_title))
        
        # Diameter
        diameter = Line(
            triangle.get_vertices()[2],
            2 * circumcenter - triangle.get_vertices()[2],
            color=RED
        )
        D_label = MathTex("D").next_to(diameter.get_end(), DOWN)
        self.play(Create(diameter), Write(D_label))
        self.wait(2)

        # New triangle CDB
        triangle_CDB = Polygon(
            triangle.get_vertices()[2],
            triangle.get_vertices()[1],
            diameter.get_end(),
            color=GREEN,
            fill_opacity=0.5
        )
        self.play(Create(triangle_CDB))
        self.wait(2)
        
        # Altitude
        altitude = DashedLine(
            triangle.get_vertices()[2],
            triangle.get_vertices()[2] + DOWN * 3,
            color=ORANGE
        )
        h_label = MathTex("H").next_to(triangle.get_vertices()[2] + DOWN * 3, DOWN)
        self.play(Create(altitude))
        self.wait(2)

        # Similar Triangles
        similar_triangles_text = Tex("$\\triangle ADC \\sim \\triangle HBC$").to_edge(RIGHT)
        self.play(Write(similar_triangles_text))
        self.wait(2)

        # Ratios
        ratios = MathTex("\\frac{\overline{CB}}{2R} = \\frac{\overline{CH}}{\overline{CA}}").next_to(similar_triangles_text, DOWN, buff=0.5)
        self.play(Write(ratios))
        self.wait(2)
        
        h_formula = MathTex("\overline{CH} = \\frac{\overline{BC}*\overline{CA}}{2R}").move_to(ratios)
        self.play(Transform(ratios, h_formula))
        self.wait(2)

        # Final Area Formula
        area_formula_2 = MathTex("Area = \\frac{1}{2}\overline{AB}*\overline{CH}").next_to(ratios, DOWN, buff=0.5)
        self.play(Write(area_formula_2))
        self.wait(2)

        final_formula_sim = MathTex("Area = \\frac{1}{2}\overline{AB} \\left( \\frac{\overline{BC}*\overline{CA}}{2R} \\right)").move_to(area_formula_2)
        self.play(Transform(area_formula_2, final_formula_sim))
        self.wait(2)
        
        # End Scene
        self.play(
            FadeOut(
            final_formula_sim,
            similar_triangles_text,
            altitude,
            triangle_CDB,
            similarity_proof_title,
            h_formula,
            ratios,
            area_formula_2,
            diameter,
            D_label
            ))
        final_text = MathTex("A = \\frac{abc}{4R}", font_size=40).next_to(title, DOWN*23)
        self.play(Write(final_text))
        self.wait(4)
        self.play(
            FadeOut(
            title,
            final_text,
            triangle,
            circumcircle,
            a_label,
            b_label,
            c_label,
            circumradius,
            R_label
            ))
