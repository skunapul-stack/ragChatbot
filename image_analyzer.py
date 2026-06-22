import google.generativeai as genai
from PIL import Image

genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_image(uploaded_file):

    image = Image.open(uploaded_file)

    response = model.generate_content(
        ["Describe this image", image]
    )

    return response.text