import base64
import requests

with open("/home/rdslater/projects/vlm/data/download/OCTDL/AMD/amd_8471655_1.jpg", "rb") as f:
    b64_image = base64.b64encode(f.read()).decode("utf-8")

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "qwen3-vl:8b-instruct",
        "messages": [
            {
                "role": "user",
                "content": "What is in this image?",
                "images": [b64_image],
            }
        ],
        "stream": False,
    },
)

print(response.json()["message"]["content"])

# Expected Output

# in my mchine with loaded student model 7s `time python heartbeat.py`
"""
This is an **Optical Coherence Tomography (OCT) scan** of the retina.

It shows a cross-sectional view of the layers of the retina, which is the light-sensitive tissue at the back of the eye. The scan reveals a **localized thickening or elevation** in the central part of the retina, likely indicating the presence of **subretinal fluid or intraretinal fluid**.

This type of finding is commonly associated with conditions such as:

- **Diabetic Macular Edema (DME)**
- **Central Serous Chorioretinopathy (CSC)**
- **Age-related Macular Degeneration (AMD)**, particularly in its wet form
- **Macular Edema** from other causes (like retinal vein occlusion)

The scan is useful for diagnosing and monitoring these conditions, allowing clinicians to assess the extent and progression of retinal changes.

---

**Note:** Without clinical context or patient history, the exact diagnosis cannot be confirmed. An OCT scan is typically interpreted in conjunction with other clinical findings and patient symptoms.
"""
