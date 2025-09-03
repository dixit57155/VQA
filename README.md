## How to Run

### Step 1: Start FastAPI backend

uvicorn app.api:app --reload --host 0.0.0.0 --port 8000



### Step 2: Start Streamlit Frontend (in another terminal)
streamlit run app/ui_streamlit.py


### Step 3: Open Your Browser

1. Open your web browser.
2. Upload an image.
3. Ask a question about the image.
4. View the answer displayed below the uploaded image.







---

## CPU-friendly Model Loading (`vlm_infer.py`)

- Uses `blip2-flan-t5-xl` for CPU-friendly inference.
- Loads the processor and model once at startup.
- Provides an `answer()` method to generate responses for image + question input.

---

## FastAPI Backend (`api.py`)

- Provides a POST endpoint `/v1/answer`.
- Receives image (base64) and question.
- Decodes the image and passes it to the VLM model.
- Returns the generated answer as JSON.

---

## Streamlit Frontend (`ui_streamlit.py`)

- Allows users to upload an image and type a question.
- Sends request to FastAPI backend with image and question.
- Displays the uploaded image and generated answer.

---

## Schemas (`schemas.py`)

- Defines `Query` model with `image_b64` and `question` fields for request validation.

---

## Requirements (`requirements.txt`)



