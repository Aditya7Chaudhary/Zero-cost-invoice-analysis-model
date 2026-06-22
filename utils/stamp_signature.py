from your_signature_pipeline import process_single_image

def detect_stamp_signature(image_path):
    result = process_single_image(image_path)

    stamp = {
        "present": len(result["stamps"]) > 0,
        "bbox": result["stamps"][0] if result["stamps"] else None
    }

    signature = {
        "present": len(result["signatures"]) > 0,
        "bbox": result["signatures"][0] if result["signatures"] else None
    }

    return {
        "stamp": stamp,
        "signature": signature
    }
