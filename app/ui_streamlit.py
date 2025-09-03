

import streamlit as st
import requests
import base64

st.set_page_config(page_title="Visual QA", layout="centered")
st.title("Visual Question Answering System")

image_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
question = st.text_input("Ask a question about the image")

if st.button("Answer"):
    if image_file and question:
        img_bytes = image_file.read()
        img_b64 = base64.b64encode(img_bytes).decode()

        try:
            response = requests.post(
                "http://localhost:8000/v1/answer",
                json={"image_b64": img_b64, "question": question},
                timeout=300
            )
            st.image(img_bytes, caption="Uploaded Image", use_column_width=True)
            st.subheader("Answer:")
            st.write(response.json().get("answer", "Error"))
        except Exception as e:
            st.error(f"Error connecting to backend: {e}")
    else:
        st.warning("Please upload an image.")
