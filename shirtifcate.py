from fpdf import FPDF

user_input = input("Please enter your name")
pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.add_page()
pdf.set_font("Arial", size=100)
pdf.image("shirtificate.png" , x = 10 , y = 10, w = 190)
pdf.set_text_color(255, 255, 255)

# 3. Move the cursor down the Y-axis to the chest area (140mm from the top)
pdf.set_y(140)
pdf.cell(w=0, h=10, txt=f"{user_input} took CS50", align="C")
pdf.output("shirtficate.pdf")