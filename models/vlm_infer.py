
from transformers import AutoProcessor, AutoModelForVision2Seq
import torch
from PIL import Image

class VLM:
    def __init__(self,
                 model_id="Salesforce/blip2-flan-t5-xl",
                 # model_id="Salesforce/blip2-flan-t5-small",  # ~1GB, CPU-friendly
        device="cpu"):
        # CPU-only, use float32
        self.processor = AutoProcessor.from_pretrained(model_id, trust_remote_code=True, use_fast=True)
        self.model = AutoModelForVision2Seq.from_pretrained(
            model_id,
            torch_dtype=torch.float32,
            device_map={"": "cpu"},  # force CPU
            trust_remote_code=True
        )

    def answer(self, image_path, question):
        image = Image.open(image_path).convert("RGB")
        prompt = f"USER: <image>\n{question}\nASSISTANT:"
        inputs = self.processor(images=image, text=prompt, return_tensors="pt").to("cpu")
        output = self.model.generate(**inputs, max_new_tokens=128)
        return self.processor.batch_decode(output, skip_special_tokens=True)[0]
