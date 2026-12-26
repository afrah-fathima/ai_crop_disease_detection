# AI Crop Disease Detection and Advisory System

A Streamlit prototype that classifies a leaf image using a TensorFlow/Keras MobileNetV2 model trained on PlantVillage, displays a confidence score, creates a Grad-CAM heatmap, and provides basic multilingual guidance.

## Features

- Upload JPG, JPEG, or PNG leaf images.
- Predict a PlantVillage class and show confidence plus top predictions.
- Refuse to present a confident diagnosis below a configurable threshold (default: 65%).
- Grad-CAM visualization to show image regions that influenced the prediction.
- General advisory text in English, Hindi, Malayalam, and Urdu.

## Project structure

```text
ai_crop_disease_detection/
├── app.py
├── train.py
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── advisory.py
│   └── gradcam.py
├── models/
│   └── (trained model and class_names.json go here)
└── notebooks/
    └── Google_Colab_Training_Guide.md
```

## 1. Environment setup

Recommended: Python 3.10 or 3.11. TensorFlow 2.15.1 is pinned for compatibility.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, activate with `.venv\Scripts\activate`.

## 2. Get PlantVillage

Download the PlantVillage dataset from a trusted dataset source (for example, the PlantVillage dataset page on Kaggle or the original research repository). Check the dataset licence and terms before redistribution.

Extract it so that each disease category is a subfolder containing images, for example:

```text
PlantVillage/
├── Tomato___Early_blight/
│   ├── image1.jpg
│   └── ...
├── Tomato___healthy/
├── Potato___Late_blight/
└── ...
```

The training script expects one class folder per category. If your downloaded archive has an extra parent folder, point `--data_dir` to the folder that directly contains the class folders.

## 3. Train the model

From the project root:

```bash
python train.py --data_dir PlantVillage --epochs 8
```

Optional fine-tuning after the first training stage:

```bash
python train.py --data_dir PlantVillage --epochs 8 --fine_tune_epochs 5
```

The first run downloads MobileNetV2 ImageNet weights, so internet access is needed. Training is much faster on a GPU (Google Colab is recommended). The script creates:

- `models/crop_disease_model.keras`
- `models/class_names.json`

## 4. Run the website

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`).

## 5. Google Colab

See `notebooks/Google_Colab_Training_Guide.md` for the Colab workflow. Upload or mount the dataset, install requirements, run `train.py`, then download the generated `models` folder and place it in this project.

## Important limitations

- The ZIP contains source code, not the PlantVillage image dataset or a trained model. Those files are large and have separate distribution/licensing terms.
- PlantVillage is a controlled image dataset. Real farm photos can differ in lighting, background, camera quality, crop variety, and disease stage. A high confidence score does not guarantee correctness.
- Grad-CAM is an explanation aid, not proof that the model reasoned correctly.
- The treatment text is general educational guidance, not a crop-specific prescription. Confirm diagnosis and treatment with a local agricultural extension officer. Always follow local regulations and product labels.
- The 65% threshold is a starter setting, not a scientifically validated safety threshold. Tune it using a separate validation/test set and measure false positives/false negatives before real-world use.

## Suggested project evaluation

Keep a held-out test set that is not used during training. Report accuracy, precision, recall, F1-score, and a confusion matrix. Test with real-world images from different farms and lighting conditions. Do not present training accuracy as proof of field performance.
