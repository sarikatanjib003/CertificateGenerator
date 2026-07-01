import streamlit as st
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

st.title("Automatic Certificate Generator")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    for index, row in df.iterrows():

        image = Image.open("certificate_template.png")
        draw = ImageDraw.Draw(image)

        try:
            font = ImageFont.truetype("arial.ttf", 50)
        except:
            font = ImageFont.load_default()

        name = row["Name"]

        # Adjust these coordinates if needed
        draw.text((400, 600), name, fill="black", font=font)

        st.image(image, caption=name)

        buffer = BytesIO()
        image.save(buffer, format="PNG")

        st.download_button(
            label=f"Download {name}'s Certificate",
            data=buffer.getvalue(),
            file_name=f"{name}_certificate.png",
            mime="image/png"
        )

