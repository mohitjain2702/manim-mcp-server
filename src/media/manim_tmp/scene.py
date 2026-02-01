from manim import *

class PythagoreanTheorem(Scene):
    def construct(self):
        # Title
        title = Text("Pythagorean Theorem", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Create a 3-4-5 right triangle
        triangle = Polygon(
            ORIGIN,
            RIGHT * 4,
            UP * 3,
            color=WHITE,
            stroke_width=3
        )
        triangle.move_to(ORIGIN)
        
        # Show the triangle
        self.play(Create(triangle))
        self.wait(1)
        
        # Create squares on each side
        square_a = Square(side_length=3, color=RED, fill_opacity=0.6)
        square_a.next_to(triangle.get_left(), LEFT, buff=0)
        square_a.align_to(triangle.get_bottom(), DOWN)
        
        square_b = Square(side_length=4, color=GREEN, fill_opacity=0.6)
        square_b.next_to(triangle.get_bottom(), DOWN, buff=0)
        square_b.align_to(triangle.get_left(), LEFT)
        
        # Hypotenuse square (rotated)
        square_c = Square(side_length=5, color=BLUE, fill_opacity=0.6)
        angle = np.arctan2(3, 4)
        square_c.rotate(angle, about_point=ORIGIN)
        square_c.shift(RIGHT * 2 + UP * 1.5)
        
        # Animate squares appearing
        self.play(FadeIn(square_a, scale=0.5))
        self.wait(0.5)
        self.play(FadeIn(square_b, scale=0.5))
        self.wait(0.5)
        self.play(FadeIn(square_c, scale=0.5))
        self.wait(1)
        
        # Show areas
        area_a_text = MathTex("3^2 = 9", color=RED, font_size=36)
        area_a_text.move_to(square_a.get_center())
        
        area_b_text = MathTex("4^2 = 16", color=GREEN, font_size=36)
        area_b_text.move_to(square_b.get_center())
        
        area_c_text = MathTex("5^2 = 25", color=BLUE, font_size=36)
        area_c_text.move_to(square_c.get_center())
        
        self.play(Write(area_a_text), Write(area_b_text), Write(area_c_text))
        self.wait(2)
        
        # Show the equation
        equation = MathTex("a^2 + b^2 = c^2", font_size=48)
        equation.to_edge(DOWN)
        self.play(Write(equation))
        self.wait(1)
        
        # Show numerical proof
        proof = MathTex("9 + 16 = 25", font_size=48, color=YELLOW)
        proof.next_to(equation, UP)
        self.play(Write(proof))
        self.wait(2)
        
        # Highlight
        box = SurroundingRectangle(proof, color=YELLOW, buff=0.2)
        self.play(Create(box))
        self.wait(2)
