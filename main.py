from fastapi import FastAPI
from pydantic import BaseModel
import requests
from PIL import Image
from io import BytesIO
import pytesseract
import google.generativeai as genai
import json
import re
import pytesseract
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ✅ Gemini API Key (keep your real key here)
#genai.configure(api_key="AIzaSyAvGOq_cpBQJU94GrKiQWkmqGvO7K17nQY")

app = FastAPI()

class BillRequest(BaseModel):
    document: str

@app.get("/")
def home():
    return {"message": "Bill Extraction API (FINAL VERSION) is running"}

def parse_ai_text_to_items(ai_text: str):
    items = []
    pattern = r"- item name: (.*?)\n- item rate: ([\d.]+)\n- item quantity: ([\d.]+)\n- item amount: ([\d.]+)"

    matches = re.findall(pattern, ai_text)

    for match in matches:
        item = {
            "item_name": match[0].strip(),
            "item_rate": float(match[1]),
            "item_quantity": float(match[2]),
            "item_amount": float(match[3])
        }
        items.append(item)

    return items

def parse_ai_text_to_items(ai_text: str):
    import re
    items = []
    pattern = r"- item name: (.*?)\n- item rate: ([\d.]+)\n- item quantity: ([\d.]+)\n- item amount: ([\d.]+)"

    matches = re.findall(pattern, ai_text)

    for match in matches:
        items.append({
            "item_name": match[0].strip(),
            "item_rate": float(match[1]),
            "item_quantity": float(match[2]),
            "item_amount": float(match[3])
        })

    return items


@app.post("/extract-bill-data")
def extract_bill_data(request: BillRequest):
    try:
        # 1. Download image
        response = requests.get(request.document, timeout=15)
        image = Image.open(BytesIO(response.content))

        # 2. OCR
        ocr_text = pytesseract.image_to_string(image)

        # 3. Gemini text call
        model = genai.GenerativeModel("models/gemini-pro-latest")
        prompt = f"""
        Extract all bill line items in this exact format:

        - item name: xxx
        - item rate: 0.00
        - item quantity: 0
        - item amount: 0.00

        OCR TEXT:
        {ocr_text}
        """

        result = model.generate_content(prompt)
        ai_text = result.text

        # 4. Convert to structured JSON
        bill_items = parse_ai_text_to_items(ai_text)

        final_response = {
            "is_success": True,
            "token_usage": {
                "total_tokens": 0,
                "input_tokens": 0,
                "output_tokens": 0
            },
            "data": {
                "pagewise_line_items": [
                    {
                        "page_no": "1",
                        "page_type": "Final Bill",
                        "bill_items": bill_items
                    }
                ],
                "total_item_count": len(bill_items)
            }
        }

        return final_response

    except Exception as e:
        return {
            "is_success": False,
            "message": str(e)
        }
