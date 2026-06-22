from your_qwen_pipeline import process_single_invoice
import re

# Known tractor brands to REMOVE from model name
KNOWN_BRANDS = [
    "MAHINDRA", "SONALIKA", "SWARAJ", "JOHN DEERE",
    "KUBOTA", "NEW HOLLAND", "FARMTRAC",
    "POWERTRAC", "EICHER", "MASSEY FERGUSON",
    "INDO FARM", "PREET", "ACE", "FORCE"
]

def clean_model_name(model_name):
    if not model_name:
        return None
    
    cleaned = model_name
    
    # Remove brand names
    for brand in KNOWN_BRANDS:
        cleaned = re.sub(rf"\b{brand}\b", "", cleaned, flags=re.IGNORECASE)
    
    # Remove extra spaces
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    
    return cleaned

def extract_invoice_fields(image_path):
    result = process_single_invoice(image_path)

    raw_model = result.get("model_name")

    cleaned_model = clean_model_name(raw_model)

    return {
        "dealer_name": result.get("dealer_name"),
        "model_name": cleaned_model,  # BRAND STRIPPED
        "horse_power": int(result.get("horse_power") or 0),
        "asset_cost": int(result.get("asset_cost") or 0)
    }
