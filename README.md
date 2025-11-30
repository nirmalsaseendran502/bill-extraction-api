# Bill Extraction API – Hackathon Submission

This project extracts line-item details from multi-page medical/pharmacy bills and returns structured JSON output as required by the HackRx problem statement.

---

## ✅ Features
- Accepts a bill image URL
- Performs OCR using Tesseract
- Uses Gemini AI to structure data
- Extracts:
  - Item name
  - Item rate
  - Item quantity
  - Item amount
- Supports:
  - `pagewise_line_items`
  - `total_item_count`
- Matches the **exact hackathon API schema**

---

## ✅ API Endpoint

### POST /extract-bill-data

**Request Body**
```json
{
  "document": "https://hackrx.blob.core.windows.net/assets/datathon-IIT/sample_3.png?sv=2025-07-05&spr=https&st=2025-11-24T14%3A24%3A39Z&se=2026-11-25T14%3A24%3A00Z&sr=b&sp=r&sig=egKAmIUms8H5f3kgrGXKvcfuBVlQp0Qc2tsfxdvRgUY%3D"
}
