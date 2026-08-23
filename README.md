# AI Health Multimodal Screening Platform

A Streamlit hub that combines computer vision (OpenCV + PyTorch), machine
learning (scikit-learn), agent-style orchestration, RAG-grounded explanations
(Claude + Chroma), and Firebase auth/storage.

**⚠️ This is a screening/demo tool, not a medical device. It is not a
diagnosis. Always consult a licensed healthcare provider.**

## What's included

| Module | What it does |
|---|---|
| `app.py` | Home page + system status dashboard |
| `pages/0_Login.py` | Firebase email/password login & register |
| `pages/1_Skin_Analysis.py` | Upload a skin photo → CV/ML classification |
| `pages/2_Symptom_Checker.py` | Checkbox symptoms → ML disease prediction |
| `pages/3_Posture_Video.py` | Upload video → MediaPipe pose analysis |
| `pages/4_History.py` | Per-user history from Firestore |
| `core/preprocessing.py` | OpenCV: quality checks, resizing, video frame extraction |
| `core/inference.py` | Loads and runs the trained ML/CV models |
| `core/agent.py` | Orchestration: quality gate → model → RAG → urgency decision |
| `core/rag.py` | Chroma vectorstore + Claude for grounded explanations |
| `core/firebase_auth.py` | Firebase Auth (REST) + Firestore history |
| `train_symptom_model.py` | Trains the RandomForest symptom checker |
| `train_skin_model.py` | Trains the EfficientNet skin classifier (transfer learning) |

**The app runs immediately without any setup** — models and Firebase both
have a clearly-labeled "demo mode" fallback so you can see the full UI and
flow before training real models or wiring up Firebase.

---

## Step 0 — Run it right now (demo mode)

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL Streamlit prints. Skin analysis and the symptom checker
will work with random/demo predictions (clearly labeled), Firebase pages will
show a "not configured" notice, and Login will run as a guest.

---

## Step 1 — Train the symptom-checker model (fast, ~1 minute)

```bash
python data/generate_symptom_data.py    # creates synthetic training data
python train_symptom_model.py           # trains + saves models/symptom_model.pkl
```

This uses a synthetic dataset so it works immediately. For a real project,
replace `data/symptom_dataset/symptoms.csv` with a public dataset such as
Kaggle's "Disease Symptom Prediction" dataset — just keep the same column
structure (symptom columns as 0/1, final column named `disease`) and rerun
`train_symptom_model.py`.

---

## Step 2 — Train the skin classifier (needs a real image dataset)

1. Download a dataset — good options:
   - [HAM10000](https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000) (Kaggle)
   - [ISIC Archive](https://www.isic-archive.com/)
2. Arrange it like this:
   ```
   data/skin_dataset/
       train/melanoma/*.jpg
       train/eczema/*.jpg
       train/normal/*.jpg
       val/melanoma/*.jpg
       val/eczema/*.jpg
       val/normal/*.jpg
   ```
3. Train:
   ```bash
   python train_skin_model.py
   ```
   This fine-tunes an ImageNet-pretrained EfficientNet-B0 and saves
   `models/skin_model.pth` + `models/skin_classes.json`.

The same script pattern (swap `DATA_DIR`) works for other image models —
e.g. an eye-disease model on APTOS, or a chest X-ray model on a Kaggle
pneumonia dataset — if you want to extend the hub with more modules.

---

## Step 3 — Set up RAG (grounded explanations)

1. Get an Anthropic API key: https://console.anthropic.com
2. Copy `.env.example` to `.env` and fill in `ANTHROPIC_API_KEY`
3. Add/edit files in `data/medical_knowledge/*.txt` (10 are included already
   — melanoma, eczema, psoriasis, acne, fungal infection, flu, COVID-19,
   migraine, food poisoning, allergic reaction). Add more as you add modules.
4. Build the vector index:
   ```bash
   python -c "from core.rag import build_vectorstore; build_vectorstore()"
   ```
   Rerun this any time you change files in `data/medical_knowledge/`.

Without an API key, explanations fall back to showing the raw retrieved
reference text instead of an LLM-generated summary — still useful, just
less polished.

---

## Step 4 — Set up Firebase (auth + history)

1. Go to the [Firebase Console](https://console.firebase.google.com) → **Create Project**
2. **Authentication** → Sign-in method → enable **Email/Password**
3. **Firestore Database** → Create database → start in production mode
4. **Project Settings → Service Accounts** → Generate new private key
   → downloads a JSON file. Save it as `firebase_credentials.json` in the
   project root (this file is git-ignored — never commit it).
5. **Project Settings → General** → copy the **Web API Key**
6. In your `.env`:
   ```
   FIREBASE_WEB_API_KEY=paste-your-web-api-key
   FIREBASE_CREDENTIALS_PATH=firebase_credentials.json
   ```
7. Set Firestore security rules (Console → Firestore → Rules) so each user
   can only touch their own data (this matters most if you later add
   client-side Firestore access, e.g. a companion mobile app):
   ```
   rules_version = '2';
   service cloud.firestore {
     match /databases/{database}/documents {
       match /users/{userId} {
         allow read, write: if request.auth != null && request.auth.uid == userId;
         match /screenings/{screeningId} {
           allow read, write: if request.auth != null && request.auth.uid == userId;
         }
       }
     }
   }
   ```
8. Restart the app: `streamlit run app.py`. The Login page should now allow
   real registration/login, and screenings will save to Firestore, visible
   on the History page.

**Important:** standard Firestore is **not HIPAA-compliant** unless you're
on a paid GCP plan with a signed BAA. Fine for a demo/portfolio project —
flag this clearly if anyone might mistake it for production-ready.

---

## Step 5 — (Optional) Add Grad-CAM heatmaps

To visually show *where* the skin model is focusing (builds trust in a demo):

```bash
pip install pytorch-grad-cam
```

```python
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.image import show_cam_on_image

def generate_heatmap(model, img_tensor, target_layer, original_img):
    cam = GradCAM(model=model, target_layers=[target_layer])
    grayscale_cam = cam(input_tensor=img_tensor)[0]
    return show_cam_on_image(original_img / 255.0, grayscale_cam, use_rgb=True)
```

Call this in `pages/1_Skin_Analysis.py` after prediction and display with
`st.image(heatmap)` next to the original upload.

---

## Step 6 — Deploy

### Option A: Streamlit Community Cloud (free, easiest)
1. Push this project to a **public or private** GitHub repo (make sure
   `.env` and `firebase_credentials.json` are excluded via `.gitignore` —
   already set up for you)
2. Go to [share.streamlit.io](https://share.streamlit.io) → New app →
   connect your repo → set main file to `app.py`
3. In the app's **Settings → Secrets**, paste your env variables in TOML format:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-..."
   FIREBASE_WEB_API_KEY = "..."
   ```
4. For the Firebase service account JSON, since Streamlit Cloud secrets
   are TOML, either:
   - Paste the JSON contents as a single secret string and write it to a
     temp file at app startup (`core/config.py` can be adjusted to read
     `st.secrets["FIREBASE_CREDENTIALS_JSON"]` and dump it to disk), or
   - Store it in a private cloud bucket and fetch it at startup.
5. Note: large model weights (`skin_model.pth`) may exceed GitHub's 100MB
   file limit — use [Git LFS](https://git-lfs.github.com/) or host the
   weights externally (e.g. Hugging Face Hub) and download them on startup.

### Option B: Hugging Face Spaces
1. Create a new Space → SDK: Streamlit
2. Push this repo to the Space's git remote
3. Add secrets under Space Settings → Repository secrets
4. Spaces has more generous storage for model weights than GitHub

### Option C: Your own server (Docker)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```
```bash
docker build -t health-screening-app .
docker run -p 8501:8501 --env-file .env health-screening-app
```

---

## Things you still need to do yourself

1. **Download real datasets** for image models (HAM10000, APTOS, chest X-ray) — not included, due to size/licensing.
2. **Run the two training scripts** and confirm accuracy is acceptable before demoing.
3. **Get your own API keys**: Anthropic API key, Firebase project.
4. **Expand `data/medical_knowledge/`** if you add more screening modules (eye, X-ray, dental, etc.) — RAG quality depends on this content.
5. **Review Firestore security rules** before putting this anywhere public.
6. **Decide on image/video storage**: this build does NOT persist uploaded images/videos anywhere — only prediction summaries go to Firestore. If you want to store the media itself, add Firebase Storage upload calls, and think carefully about privacy/compliance implications for health imagery.
7. **Add more modules** if desired (eye screening, X-ray, dental) — reuse the same `preprocessing.py` → `inference.py` → `agent.py` → `rag.py` pattern.
8. **Test on real (anonymized) images** before showing this to anyone as more than a portfolio piece.
