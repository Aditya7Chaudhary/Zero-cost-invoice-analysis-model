import time
import json
import argparse
from utils.ocr_pipeline import extract_invoice_fields
from utils.stamp_signature import detect_stamp_signature
from utils.confidence import compute_confidence
from utils.cost_estimator import estimate_cost

def main(image_path, output_path):
    start_time = time.time()

    # Single image only (as evaluator clarified)
    fields = extract_invoice_fields(image_path)

    stamp_sig = detect_stamp_signature(image_path)

    confidence = compute_confidence(fields, stamp_sig)

    processing_time = round(time.time() - start_time, 3)

    cost_usd = estimate_cost(processing_time)

    final_output = {
        "doc_id": image_path.split("/")[-1].split(".")[0],
        "fields": {
            "dealer_name": fields.get("dealer_name"),
            "model_name": fields.get("model_name"),  # BRAND REMOVED
            "horse_power": fields.get("horse_power"),
            "asset_cost": fields.get("asset_cost"),
            "signature": stamp_sig["signature"],
            "stamp": stamp_sig["stamp"]
        },
        "confidence": confidence,
        "processing_time_sec": processing_time,
        "cost_estimate_usd": cost_usd
    }

    with open(output_path, "w") as f:
        json.dump(final_output, f, indent=2)

    print("✅ Extraction Completed")
    print(f"📄 Output saved at: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("image_path", help="First CLI argument = Invoice Image Path")
    parser.add_argument("--output", default="sample_output/result.json")

    args = parser.parse_args()
    main(args.image_path, args.output)