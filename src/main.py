from google import genai
import os
from dotenv import load_dotenv
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Escreva uma fábula curta em LaTeX"
)

latex_text = response.text

doc = SimpleDocTemplate("fabula.pdf")
styles = getSampleStyleSheet()
story = []

story.append(Paragraph("Saída do Gemini (LaTeX como texto):", styles["Heading2"]))
story.append(Spacer(1, 12))
story.append(Paragraph(latex_text.replace("\n", "<br/>"), styles["Normal"]))

doc.build(story)

print("✅ PDF gerado com sucesso: fabula.pdf")
