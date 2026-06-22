import fitz
import os
import uuid
import cv2

def load_document(path):
    doc_id = os.path.basename(path).split(".")[0]

    images = []

    if path.lower().endswith(".pdf"):
        pdf = fitz.open(path)
        for page in pdf:
            pix = page.get_pixmap(dpi=300)
            img_path = f"/tmp/{uuid.uuid4()}.png"
            pix.save(img_path)
            images.append(img_path)
    else:
        images = [path]

    return images, doc_id
