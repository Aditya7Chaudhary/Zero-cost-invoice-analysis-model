# VLM-CV DocFusion

**Zero-Cost, End-to-End Multimodal Document Field Extraction System**

---

## Overview

**VLM-CV DocFusion** is a fully open-source, end-to-end **Document AI pipeline** developed as a hackathon solution for extracting structured information from **tractor loan quotations** under strict real-world constraints:

* **Multilingual documents** (English + Indian vernacular languages)
* **Highly variable layouts** (scanned, photographed, handwritten)
* **No labeled training data**
* **Hard GPU limit of 16 GB VRAM**
* **Absolutely zero cost**
 **No paid APIs, no cloud inference, no hidden credits**

The system is designed to be **reproducible**, **offline-capable**, and **deployable on free platforms** such as Google Colab and Kaggle, while maintaining strong document-level accuracy.

---

## Problem Decomposition

To maximize accuracy and efficiency, the problem was intentionally split into **two independent but tightly integrated sub-systems**:

1. **Textual & Semantic Field Extraction (VLM-centric)**
2. **Visual Detection of Dealer Stamps & Signatures (CV-centric)**

This fusion of **Vision-Language Models (VLMs)** and **Computer Vision (CV)** forms the core philosophy behind **VLM-CV DocFusion**.

---

## System Architecture (High-Level)

```
Input PDF / Image
        |
        v
 Image Preprocessing
        |
        v
 +-----------------------------+
 |     Hunyuan OCR (1B)        |
 |  - Text extraction          |
 |  - Bounding boxes           |
 +-----------------------------+
        |
        v
 +-----------------------------+
 |   Language Detection Layer  |
 |  (Per text segment)         |
 +-----------------------------+
        |
        v
 +-----------------------------+
 | Qwen3-8B VLM (via Unsloth)  |
 | - Field reasoning           |
 | - OCR + image grounding     |
 | - External tractor DB      |
 +-----------------------------+
        |
        v
 Structured Fields (JSON)
        |
        +------------------------------+
        |                              |
        v                              v
Stamp Detection                  Signature Detection
(YOLOv26n + SAM3)                (YOLOv26n + SAM3)
        |
        v
 Final JSON Output (Zero Cost)
```

---

## 🔹 Part 1: Text & Semantic Extraction Pipeline

### Why Qwen3-8B VLM?

**Qwen3-8B VLM** was used to extract the following four textual fields:

* Dealer Name
* Model Name
* Horse Power
* Asset Cost

However, running an 8B-parameter VLM under a **16 GB VRAM constraint** required careful system-level optimization.

### Unsloth for Efficient Inference

To enable large-model inference on limited hardware, **Unsloth** was used. It provides:

* Memory-efficient inference
* Support for fine-tuning and serving large models
* Stable execution on **Google Colab and Kaggle (16 GB VRAM)**

This made it possible to deploy Qwen3-8B **without any paid infrastructure**.

---

## 🔹 OCR Layer: Why Hunyuan OCR?

After evaluating multiple OCR engines, **Hunyuan OCR** was selected due to:

* Strong benchmark performance
* Better accuracy than PaddleOCR on our dataset
* Lightweight architecture (**~1B parameters**)
* Smooth inference on 16 GB VRAM

### OCR’s Role in VLM-CV DocFusion

The system **does not rely on the VLM to directly read text**. Instead:

1. Hunyuan OCR extracts precise textual content
2. Extracted text is passed to Qwen3 as structured input

This design:

* Prevents spelling hallucinations
* Preserves exact tractor model names
* Improves numeric field reliability

---

## 🔹 Tractor Knowledge Injection (Critical Design Choice)

Qwen does not contain fine-grained tractor-domain knowledge by default.

To address this limitation:

* **818 tractor model names** were scraped from **tractorjunction.com**
* Data was collected using **Perplexity web search during development**
* The final list was embedded as a **local, hardcoded database**

At inference time:

*  No internet
*  No APIs
*  No runtime cost

This ensured **exact model matching** and eliminated hallucinated assets.

---

## Multilingual & Vernacular Language Handling

### Initial Attempt

* Indian Photo OCR was evaluated
* Found to be slow and unreliable

### Final Strategy (Adopted)

1. Detect language **per OCR text segment**
2. If vernacular text is detected:

   * Qwen generates the **English semantic equivalent**
   * `googletrans` library translates it back to the detected language

This hybrid approach preserved:

* Accuracy
* Speed
* Language consistency
* Zero-cost execution

---

## 🔹 Part 2: Stamp & Signature Detection

### Why Qwen Was Not Used

* Inconsistent detection performance
* Poor bounding box precision
* Failed to reliably meet IoU ≥ 0.5 requirements

---

## 🔍 Model Exploration for Visual Detection

### YOLOv8 (Fine-Tuned)

* Popular baseline
* Poor performance on diverse stamp and signature styles

### SAM3 (Segment Anything v3)

* Strong zero-shot region proposals
* Good spatial coverage
* However:

  * Prompt engineering gave diminishing returns
  * Fine-tuning requires **24 GB VRAM**  (not allowed)

---

## Final Visual Strategy: VLM-CV Fusion Ensemble

### Step 1: YOLOv26n

* Lightweight detector
* Trained using a Roboflow dataset
* Generates candidate regions

### Step 2: SAM3 Integration

* Refines YOLO detections
* Improves spatial accuracy
* Outputs final bounding boxes

This **YOLOv26n + SAM3 fusion** achieved acceptable IoU while respecting:

* 16 GB VRAM constraint
* Hackathon rules
* Zero-cost requirement

---

## Cost Analysis (Critical Requirement)

### Total Cost: **$0.00**

| Component   | Cost                        |
| ----------- | --------------------------- |
| OCR         | Free (Hunyuan OCR)          |
| VLM         | Free (Qwen3-8B via Unsloth) |
| Detection   | Free (YOLOv26n + SAM3)      |
| Translation | Free (open-source library)  |
| Hosting     | Free (Colab / Kaggle)       |
| APIs        | **None used**               |

> **There is no paid API, no cloud billing, and no hidden usage cost.
> VLM-CV DocFusion runs entirely at zero monetary cost.**

---

## Output Format

Each document produces a structured JSON output:

```json
{
  "dealer_name": "ABC Tractors Pvt Ltd",
  "model_name": "Mahindra 575 DI",
  "horse_power": 50,
  "asset_cost": 525000,
  "signature": {
    "present": true,
    "bbox": [x1, y1, x2, y2]
  },
  "stamp": {
    "present": true,
    "bbox": [x1, y1, x2, y2]
  },
  "confidence": 0.96
}
```

---

## Reproducibility & Deployment

* Fully offline inference
* No external API dependency
* Deterministic pipeline
* Runs on:

  * Google Colab
  * Kaggle
  * Local GPU systems (≥16 GB VRAM)

---

## Key Takeaways

* Explicit **VLM + CV fusion** was critical to success
* OCR grounding significantly reduced hallucinations
* Ensemble detection outperformed single-model approaches
* Zero-cost constraint was achieved without sacrificing robustness

---

## Final Note

**VLM-CV DocFusion** demonstrates that high-accuracy, multilingual Document AI systems can be built using **only open-source components**, **no paid services**, and **commodity hardware**, making it highly suitable for real-world, cost-sensitive deployments.

---
