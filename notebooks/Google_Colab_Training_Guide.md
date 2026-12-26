# Google Colab training guide

1. Open Google Colab and select **Runtime → Change runtime type → T4 GPU** (if available).
2. Upload this project ZIP and extract it, or clone your own project repository.
3. Upload the PlantVillage dataset ZIP to Colab or mount Google Drive.
4. In a notebook cell, install dependencies:

```python
!pip install -r ai_crop_disease_detection/requirements.txt
```

5. Extract PlantVillage so the directory passed to `--data_dir` directly contains the class folders. Then train:

```python
%cd /content/ai_crop_disease_detection
!python train.py --data_dir /content/PlantVillage --epochs 8 --fine_tune_epochs 3
```

6. Download the generated model and class list:

```python
from google.colab import files
files.download("models/crop_disease_model.keras")
files.download("models/class_names.json")
```

7. Put both downloaded files in your local project's `models/` folder. Run `streamlit run app.py`.

If your dataset is stored in Google Drive, mount it with `from google.colab import drive; drive.mount('/content/drive')` and use the correct folder path.
