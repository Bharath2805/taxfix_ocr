from fastapi import FastAPI,File, UploadFile
from google.cloud import vision
import os
from fastapi.responses import JSONResponse
import base64

app=FastAPI()
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "./taxfix-471112-770ae029407a.json" 


client = vision.ImageAnnotatorClient()


@app.get("/")
async def root():
    return {"message": "Hello from FastAPI and Google Vision OCR!"}

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):
    
    file.file.seek(0)
    content = file.file.read()
    image = vision.Image(content=content)
    response = client.document_text_detection(image=image)
    if response.error.message:
        return JSONResponse(content={"error": response.error.message})

    full_text = response.full_text_annotation.text
    if not full_text:
        return JSONResponse(content={"text": "", "message": "No text found in image"})
    return JSONResponse(content={"text": full_text})




@app.post("/openai-ocr")
async def openai_ocr(file: UploadFile = File(...)):
    
    from openai import OpenAI
    client = OpenAI()

    content = await file.read()
    b64_image = base64.b64encode(content).decode("utf-8")

    mime_type = file.content_type
    if mime_type not in ["image/png", "image/jpeg", "image/gif", "image/webp"]:
        return JSONResponse(content={"error": "Unsupported image format"}, status_code=400)

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Extract all text from this German tax filing document image. "
                                "Please organize the extracted information into a well-structured JSON object "
                                "that follows the typical order and fields required for German tax filings. "
                                "Include fields like 'Festsetzung', 'Berechnung des zu versteuernden Einkommens', "
                                "'Einkommensteuer', 'Solidaritätszuschlag', 'Abrechnung' and other relevant sections. "
                                "If any numeric values are present, capture them correctly as numbers or strings. "
                                "Do not include OCR artifacts; clean the extracted data."
                            )
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{mime_type};base64,{b64_image}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=2048,
        )

        
        text = response.choices[0].message.content

        return JSONResponse(content={"text": text})

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
