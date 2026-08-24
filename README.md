<div align="center">

# ✨ CareNext

### **AI-powered multimodal health screening — built for smarter, more explainable first-level screening.**

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-CareNext-00C853?style=for-the-badge)](https://care-next-health-screening-platform.streamlit.app/)
[![Streamlit](https://img.shields.io/badge/Streamlit-2026-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Computer_Vision-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Firebase](https://img.shields.io/badge/Firebase-Auth_&_History-FFCA28?style=for-the-badge&logo=firebase&logoColor=black)](https://firebase.google.com/)

<br>

### 🚀 **[Try CareNext Live →](https://care-next-health-screening-platform.streamlit.app/)**

</div>

---

```mermaid
flowchart TD
    A["🧑‍⚕️ User"] --> B["🌐 CareNext Platform"]

    B --> C["🔐 Firebase Authentication"]
    B --> D["🧴 Skin Analysis"]
    B --> E["🩺 Symptom Checker"]
    B --> F["🧍 Posture Analysis"]
    B --> G["📜 Screening History"]

    D --> H["OpenCV Preprocessing"]
    H --> I["PyTorch / EfficientNet-B0"]
    I --> J["Skin Classification"]

    E --> K["Symptom Features"]
    K --> L["Scikit-learn Random Forest"]
    L --> M["ML Prediction"]

    F --> N["OpenCV + MediaPipe"]
    N --> O["Pose / Posture Analysis"]

    J --> P["🤖 AI Agent Orchestration"]
    M --> P
    O --> P

    P --> Q["📚 Chroma Vector Store"]
    Q --> R["🧠 Claude + RAG"]
    R --> S["💡 Grounded Explanation"]

    S --> T["⚡ Urgency & Result Layer"]
    T --> U["🔥 Firestore History"]

    C --> U
    U --> G


# 🩺 CareNext — AI Health Screening Platform


```mermaid
flowchart TD
    A["🧑‍⚕️ User"] --> B["🌐 CareNext Streamlit App"]

    B --> C["🔐 Firebase Authentication"]
    B --> D["🧴 Skin Analysis"]
    B --> E["🩺 Symptom Checker"]
    B --> F["🧍 Posture Analysis"]
    B --> G["📜 Screening History"]

    D --> H["OpenCV Preprocessing"]
    H --> I["PyTorch / EfficientNet-B0"]
    I --> J["Skin Classification"]

    E --> K["Symptom Features"]
    K --> L["Scikit-learn Random Forest"]
    L --> M["Disease Prediction"]

    F --> N["OpenCV + MediaPipe"]
    N --> O["Pose / Posture Analysis"]

    J --> P["🤖 AI Agent Orchestration"]
    M --> P
    O --> P

    P --> Q["📚 Chroma Vector Store"]
    Q --> R["🧠 Claude / RAG Explanation"]
    R --> S["⚡ Urgency & Result Layer"]

    C --> T["🔥 Firestore"]
    S --> T
    T --> G

    style A stroke-width:2px
    style B stroke-width:3px
    style P stroke-width:3px
    style S stroke-width:2px
```

<div align="center">

# ✨ CareNext

### **AI-powered multimodal health screening — built for smarter, more explainable first-level screening.**

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-CareNext-00C853?style=for-the-badge)](https://care-next-health-screening-platform.streamlit.app/)
[![Streamlit](https://img.shields.io/badge/Streamlit-2026-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Computer_Vision-EE4C2C?style=for-the-badge\&logo=pytorch\&logoColor=white)](https://pytorch.org/)
[![Firebase](https://img.shields.io/badge/Firebase-Auth_&_History-FFCA28?style=for-the-badge\&logo=firebase\&logoColor=black)](https://firebase.google.com/)

**[🌐 Try CareNext Live →](https://care-next-health-screening-platform.streamlit.app/)**

</div>

---

## 🧠 What is CareNext?

**CareNext** is a multimodal AI health-screening platform that brings multiple screening workflows into one Streamlit application.

Instead of building isolated ML demos, CareNext combines:

* 🧴 **Computer Vision** for skin-image screening
* 🩺 **Machine Learning** for symptom-based screening
* 🧍 **Pose Estimation** for posture analysis
* 🤖 **Agent-style orchestration** for coordinating the screening pipeline
* 📚 **RAG** for grounded medical explanations
* 🧠 **Claude** for natural-language explanations
* 🔎 **Chroma** for semantic medical-knowledge retrieval
* 🔐 **Firebase Authentication** for user accounts
* ☁️ **Firestore** for screening history
* 🛡️ **Quality gates and urgency logic** before presenting results

> ⚠️ **Important:** CareNext is a **screening/demo and educational project, not a medical device and not a diagnostic system.** Predictions can be incorrect. Results must not be used for self-diagnosis, treatment decisions, or emergencies. Always consult a qualified healthcare professional.

---

# 🚀 Live Demo

### 👉 [Open CareNext — AI Health Screening](https://care-next-health-screening-platform.streamlit.app/)

The deployed application demonstrates the complete CareNext experience through a browser-based Streamlit interface.

### Core experience

```text
Upload / Enter Information
          ↓
     Quality Gate
          ↓
    ML / CV Analysis
          ↓
  Agent Orchestration
          ↓
 RAG Knowledge Retrieval
          ↓
   AI Explanation
          ↓
 Urgency / Screening Result
          ↓
    Save Screening
          ↓
      History
```

---

# 🌟 Why CareNext?

Most beginner healthcare ML projects stop at:

> **Input → Model → Prediction**

CareNext goes further:

> **Input → Validation → Model → Orchestration → Knowledge Retrieval → Explanation → Urgency → History**

This makes the project a demonstration of how **AI, machine learning, computer vision, retrieval systems, authentication, and cloud persistence** can work together inside one application.

---

# 🧩 Key Features

| Feature                   | Description                                                              |
| ------------------------- | ------------------------------------------------------------------------ |
| 🧴 **Skin Analysis**      | Upload a skin image and run computer-vision based classification         |
| 🩺 **Symptom Checker**    | Select symptoms and receive an ML-based screening prediction             |
| 🧍 **Posture Analysis**   | Upload a posture video for pose-based analysis                           |
| 🤖 **AI Agent Layer**     | Coordinates quality checks, inference, retrieval and urgency decisions   |
| 📚 **RAG**                | Retrieves relevant medical knowledge before generating explanations      |
| 🧠 **Claude Integration** | Converts retrieved medical information into understandable explanations  |
| 🔎 **Chroma Vector DB**   | Stores and retrieves medical knowledge semantically                      |
| 🔐 **Firebase Auth**      | Email/password authentication and registration                           |
| 📜 **Screening History**  | Stores per-user screening summaries in Firestore                         |
| 🛡️ **Demo Mode**         | Allows the application to run even without production ML models/services |
| 📊 **System Dashboard**   | Central landing page showing application status and available modules    |

---

# 🏗️ System Architecture

```mermaid
flowchart LR
    U["👤 User"] --> UI["Streamlit UI"]

    UI --> AUTH["Firebase Auth"]
    UI --> PRE["Preprocessing"]

    PRE --> IMG["🖼️ Image"]
    PRE --> VID["🎥 Video"]
    PRE --> SYM["🩺 Symptoms"]

    IMG --> CV["OpenCV"]
    CV --> CNN["EfficientNet-B0"]

    VID --> MP["MediaPipe"]
    MP --> POSE["Posture Analysis"]

    SYM --> RF["Random Forest"]

    CNN --> AG["🤖 Agent"]
    POSE --> AG
    RF --> AG

    AG --> RAG["📚 RAG Pipeline"]
    RAG --> CH["Chroma"]
    CH --> KNOW["Medical Knowledge"]

    KNOW --> CLAUDE["Claude"]
    CLAUDE --> EX["💡 Explanation"]

    AG --> URG["⚡ Urgency Decision"]
    EX --> RESULT["📋 Screening Result"]
    URG --> RESULT

    AUTH --> FS["🔥 Firestore"]
    RESULT --> FS
    FS --> HISTORY["📜 User History"]
```

---

# 🧠 The Three Screening Modules

## 1. 🧴 Skin Analysis

The skin-analysis module combines **computer vision + deep learning**.

### Pipeline

```mermaid
flowchart TD
    A["📷 Upload Skin Image"] --> B["Image Quality Check"]
    B --> C["OpenCV Preprocessing"]
    C --> D["Resize / Normalize"]
    D --> E["EfficientNet-B0"]
    E --> F["Classification"]
    F --> G["Agent Layer"]
    G --> H["RAG Retrieval"]
    H --> I["Claude Explanation"]
    I --> J["⚡ Screening Result"]
```

### Technology

* OpenCV
* PyTorch
* EfficientNet-B0
* Transfer learning
* Image preprocessing
* Classification pipeline
* Optional Grad-CAM explainability

The training workflow is designed around an ImageNet-pretrained **EfficientNet-B0**, which can be fine-tuned on an appropriate skin-image dataset.

Example dataset structure:

```text
data/
└── skin_dataset/
    ├── train/
    │   ├── melanoma/
    │   ├── eczema/
    │   └── normal/
    │
    └── val/
        ├── melanoma/
        ├── eczema/
        └── normal/
```

Possible datasets include:

* HAM10000
* ISIC Archive
* Other appropriately licensed medical-image datasets

> The datasets are intentionally not bundled with the repository because of size, licensing, and privacy considerations.

---

# 🩺 2. Symptom Checker

The symptom checker converts selected symptoms into a structured feature vector and feeds them into a machine-learning classifier.

### Pipeline

```mermaid
flowchart LR
    A["☑️ Selected Symptoms"] --> B["Feature Vector"]
    B --> C["Random Forest"]
    C --> D["Predicted Condition"]
    D --> E["Agent"]
    E --> F["RAG"]
    F --> G["AI Explanation"]
    G --> H["Screening Result"]
```

### Model

The current training workflow uses:

**Scikit-learn Random Forest**

The project includes a synthetic-data generation workflow so the application can be demonstrated without requiring a large external medical dataset.

### Train the model

```bash
python data/generate_symptom_data.py
python train_symptom_model.py
```

The resulting model is saved as:

```text
models/
└── symptom_model.pkl
```

For a serious research/production-oriented implementation, the synthetic dataset should be replaced with a properly sourced, validated, and appropriately licensed dataset.

---

# 🧍 3. Posture Video Analysis

CareNext also explores **video-based posture analysis**.

### Pipeline

```mermaid
flowchart TD
    A["🎥 Upload Video"] --> B["OpenCV"]
    B --> C["Frame Extraction"]
    C --> D["MediaPipe Pose"]
    D --> E["Landmark Detection"]
    E --> F["Posture Analysis"]
    F --> G["Screening Summary"]
```

### Technology

* OpenCV
* MediaPipe
* Video frame extraction
* Pose landmarks
* Posture-oriented analysis

This module demonstrates how CareNext can move beyond static images and tabular symptoms into **temporal visual data**.

---

# 🤖 AI Agent Orchestration

One of the most important parts of CareNext is the orchestration layer.

Instead of independently calling every model, the application uses an agent-style pipeline:

```mermaid
flowchart TD
    A["User Input"] --> B{"Quality Gate"}

    B -->|"❌ Poor Input"| C["Request Better Input"]
    B -->|"✅ Valid"| D["Run Model"]

    D --> E["Prediction"]
    E --> F["Retrieve Relevant Knowledge"]

    F --> G["Chroma Vector Store"]
    G --> H["Claude"]

    H --> I["Grounded Explanation"]
    I --> J["Urgency Decision"]

    J --> K["Final Screening Summary"]
```

The orchestration layer is responsible for coordinating:

1. Input quality
2. Model inference
3. Knowledge retrieval
4. Explanation generation
5. Urgency assessment
6. Final screening output

This creates a cleaner separation between:

**preprocessing → inference → reasoning → explanation → result**

---

# 📚 RAG — Retrieval-Augmented Medical Explanations

CareNext doesn't rely exclusively on an LLM's internal knowledge.

Instead, it uses a **Retrieval-Augmented Generation (RAG)** pipeline.

```mermaid
flowchart LR
    A["Prediction"] --> B["Search Medical Knowledge"]
    B --> C["Chroma Vector Store"]
    C --> D["Relevant References"]
    D --> E["Claude"]
    E --> F["Grounded Explanation"]
```

### Knowledge base

The repository includes medical-knowledge text covering example topics such as:

```text
data/medical_knowledge/
├── melanoma.txt
├── eczema.txt
├── psoriasis.txt
├── acne.txt
├── fungal_infection.txt
├── flu.txt
├── covid19.txt
├── migraine.txt
├── food_poisoning.txt
└── allergic_reaction.txt
```

The knowledge base can be expanded as additional screening modules are introduced.

### Build the vector store

```bash
python -c "from core.rag import build_vectorstore; build_vectorstore()"
```

Run this again whenever the medical knowledge files are modified.

### Why RAG?

The goal is to make explanations:

* 📖 Reference-grounded
* 🔎 More traceable
* 🧠 Context-aware
* ✍️ Easier for users to understand

If the Claude API is unavailable, the system can fall back to displaying retrieved reference material rather than completely failing the explanation stage.

---

# 🔐 Firebase Authentication

CareNext supports Firebase-based authentication.

### Capabilities

* Email/password registration
* Login
* User sessions
* Guest/demo fallback
* User-specific screening history

Architecture:

```mermaid
flowchart LR
    U["👤 User"] --> L["Login / Register"]
    L --> A["Firebase Authentication"]
    A --> S["Authenticated Session"]
    S --> C["CareNext"]
    C --> F["Firestore"]
```

---

# 📜 Screening History

After a screening workflow completes, CareNext can store a **screening summary** associated with the authenticated user.

Example conceptual structure:

```text
users/
└── {userId}/
    └── screenings/
        ├── screening_001
        ├── screening_002
        └── screening_003
```

The history page allows users to review previous screening results.

> Uploaded images and videos are **not automatically persisted as part of this workflow**. The application primarily stores screening summaries. Any future media-storage implementation should be designed with privacy and compliance requirements in mind.

---

# 🛡️ Demo Mode

One of the project's useful design decisions is the presence of **clearly labeled fallback/demo behavior**.

The application can still demonstrate its UI and workflow when:

* ML model weights are unavailable
* Firebase is not configured
* External AI credentials are unavailable

This makes the project easier to run, test, present, and evaluate.

### Demo mode ≠ real medical prediction

Demo predictions are clearly intended for demonstrating application flow and **must not be interpreted as medically valid predictions**.

---

# 🗂️ Project Structure

```text
CareNext---Health-Screening-Platform/
│
├── app.py
├── requirements.txt
├── .env.example
├── README.md
│
├── pages/
│   ├── 0_Login.py
│   ├── 1_Skin_Analysis.py
│   ├── 2_Symptom_Checker.py
│   ├── 3_Posture_Video.py
│   └── 4_History.py
│
├── core/
│   ├── preprocessing.py
│   ├── inference.py
│   ├── agent.py
│   ├── rag.py
│   ├── firebase_auth.py
│   └── config.py
│
├── data/
│   ├── generate_symptom_data.py
│   ├── symptom_dataset/
│   │   └── symptoms.csv
│   │
│   ├── medical_knowledge/
│   │   ├── melanoma.txt
│   │   ├── eczema.txt
│   │   ├── psoriasis.txt
│   │   ├── acne.txt
│   │   └── ...
│   │
│   └── skin_dataset/
│
├── models/
│   ├── symptom_model.pkl
│   ├── skin_model.pth
│   └── skin_classes.json
│
├── train_symptom_model.py
└── train_skin_model.py
```

---

# ⚙️ Technology Stack

<div align="center">

| Layer               | Technology                |
| ------------------- | ------------------------- |
| 🎨 UI               | Streamlit                 |
| 🐍 Language         | Python                    |
| 👁️ Computer Vision | OpenCV                    |
| 🧠 Deep Learning    | PyTorch                   |
| 🖼️ Image Model     | EfficientNet-B0           |
| 📊 Machine Learning | Scikit-learn              |
| 🧍 Pose Estimation  | MediaPipe                 |
| 🤖 LLM              | Claude                    |
| 📚 RAG              | Chroma                    |
| 🔐 Authentication   | Firebase Authentication   |
| 🗄️ Database        | Firestore                 |
| 🚀 Deployment       | Streamlit Community Cloud |
| 🧪 Demo Data        | Synthetic symptom dataset |

</div>

---

# 🛠️ Run Locally

## 1. Clone the repository

```bash
git clone https://github.com/amritapandey623/CareNext---Health-Screening-Platform.git
cd CareNext---Health-Screening-Platform
```

## 2. Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Start CareNext

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in your terminal.

---

# 🧪 Train the Symptom Model

```bash
python data/generate_symptom_data.py
python train_symptom_model.py
```

This generates synthetic training data and trains the Random Forest model.

---

# 🖼️ Train the Skin Model

Place the dataset into:

```text
data/skin_dataset/
```

with the appropriate training and validation folders.

Then run:

```bash
python train_skin_model.py
```

The training process generates:

```text
models/
├── skin_model.pth
└── skin_classes.json
```

---

# 📚 Configure RAG

Create a `.env` file from `.env.example`:

```bash
cp .env.example .env
```

Add your Anthropic API key:

```env
ANTHROPIC_API_KEY=your-api-key
```

Then build the vector store:

```bash
python -c "from core.rag import build_vectorstore; build_vectorstore()"
```

---

# 🔥 Configure Firebase

Create a Firebase project and enable:

* Authentication
* Email/Password sign-in
* Firestore Database

Then configure the required credentials through environment variables/secrets.

Example:

```env
FIREBASE_WEB_API_KEY=your-web-api-key
FIREBASE_CREDENTIALS_PATH=firebase_credentials.json
```

### ⚠️ Never commit credentials

Make sure sensitive files remain excluded:

```text
.env
firebase_credentials.json
```

Do **not** upload API keys, Firebase private keys, or other secrets to GitHub.

---

# ☁️ Deployment

CareNext is designed to work particularly well with **Streamlit Community Cloud**.

### Deployment flow

```mermaid
flowchart LR
    A["💻 Local Development"] --> B["GitHub Repository"]
    B --> C["Streamlit Community Cloud"]
    C --> D["🔐 Secrets"]
    D --> E["🚀 CareNext Live"]
```

### Streamlit deployment

1. Push the repository to GitHub.
2. Open Streamlit Community Cloud.
3. Connect the GitHub repository.
4. Select `app.py` as the entry point.
5. Configure required secrets.
6. Deploy.

### Current deployment

**🚀 [CareNext Live Demo](https://care-next-health-screening-platform.streamlit.app/)**

---

# 🐳 Docker Deployment

A minimal Docker setup can be used for self-hosted deployment:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build:

```bash
docker build -t carenext .
```

Run:

```bash
docker run -p 8501:8501 --env-file .env carenext
```

---

# 🔬 Optional Explainability — Grad-CAM

For the skin classifier, Grad-CAM can be added to visualize which areas of an image influenced the model.

Install:

```bash
pip install pytorch-grad-cam
```

Conceptually:

```python
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.image import show_cam_on_image

def generate_heatmap(model, img_tensor, target_layer, original_img):
    cam = GradCAM(
        model=model,
        target_layers=[target_layer]
    )

    grayscale_cam = cam(
        input_tensor=img_tensor
    )[0]

    return show_cam_on_image(
        original_img / 255.0,
        grayscale_cam,
        use_rgb=True
    )
```

This can make model behavior more visually understandable during demonstrations.

---

# 🔒 Security & Privacy Considerations

Because CareNext deals with health-related information, security is a major consideration.

### Never commit

```text
.env
firebase_credentials.json
API keys
private credentials
user health data
```

### Important considerations

* Use secrets management for API keys.
* Apply restrictive Firestore security rules.
* Avoid storing unnecessary health information.
* Do not store uploaded medical images unless absolutely necessary.
* Use anonymized data for testing.
* Validate datasets and model performance before drawing conclusions.
* Treat all model predictions as uncertain.
* Do not present the application as a medical diagnostic system.

---

# ⚠️ Medical Safety Disclaimer

**CareNext is a portfolio/research/demo application.**

It is **not**:

* ❌ A medical device
* ❌ A replacement for a doctor
* ❌ A diagnostic service
* ❌ A treatment recommendation system
* ❌ An emergency medical service

AI/ML predictions can produce false positives and false negatives.

**Never use CareNext to make medical decisions. Consult a licensed healthcare professional for proper evaluation and treatment.**

---

# 📈 Future Roadmap

CareNext is structured so additional screening modules can be plugged into the same architecture.

### Planned / Possible Extensions

* [ ] 👁️ Eye disease screening
* [ ] 🫁 Chest X-ray screening
* [ ] 🦷 Dental screening
* [ ] 🧠 Additional symptom models
* [ ] 🔬 Better medical datasets
* [ ] 📊 Model evaluation dashboard
* [ ] 📈 Confidence calibration
* [ ] 🔍 Grad-CAM visualization
* [ ] 🧠 Improved RAG evaluation
* [ ] 📚 Source citations for retrieved medical knowledge
* [ ] 🗃️ More robust screening history
* [ ] 📱 Mobile-friendly interface
* [ ] 🐳 Containerized production deployment
* [ ] 🧪 Automated ML evaluation pipeline

---

# 🧱 Extending CareNext

The architecture intentionally follows a reusable pattern:

```text
New Screening Module
        ↓
Preprocessing
        ↓
Inference
        ↓
Agent
        ↓
RAG
        ↓
Explanation
        ↓
Urgency
        ↓
History
```

For example, adding an eye-screening module could follow:

```text
Eye Image
   ↓
OpenCV Preprocessing
   ↓
Eye Disease Model
   ↓
Agent
   ↓
Eye Medical Knowledge
   ↓
RAG
   ↓
Claude
   ↓
Screening Summary
```

This makes CareNext more than a single ML model — it acts as a **modular AI screening hub**.

---

# 📊 What Makes This Project Interesting?

CareNext brings together several areas of modern software and AI engineering:

### 🤖 AI Engineering

* LLM integration
* Agent-style orchestration
* RAG
* Vector search
* Grounded explanations

### 🧠 Machine Learning

* Random Forest
* Transfer learning
* EfficientNet
* Model inference
* Dataset preparation

### 👁️ Computer Vision

* OpenCV
* Image preprocessing
* Image classification
* Video processing
* Pose estimation

### ☁️ Application Engineering

* Streamlit
* Firebase
* Firestore
* Authentication
* Cloud deployment

### 🛡️ Responsible AI

* Demo-mode separation
* Medical disclaimer
* Privacy considerations
* Grounded explanations
* Avoiding unnecessary media persistence

---

# 💡 Project Philosophy

> **Don't just predict. Validate → retrieve → explain → communicate responsibly.**

CareNext was designed around the idea that an AI-powered health application should not simply output a label.

It should also consider:

**Was the input usable?**

↓

**What does the model predict?**

↓

**What supporting knowledge is relevant?**

↓

**Can the result be explained clearly?**

↓

**How urgent might the situation be?**

↓

**How should the result be communicated safely?**

---

# 👩‍💻 Author

<div align="center">

### **Amrita Pandey**

**Computer Science & Engineering Student | AI/ML & Full-Stack Developer**

Building projects at the intersection of:

**AI 🤖 · Machine Learning 🧠 · Computer Vision 👁️ · Full-Stack Development 💻**

<br>

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)](https://github.com/amritapandey623)

</div>

---

# ⭐ Support the Project

If you found CareNext interesting:

⭐ **Star the repository**
🍴 **Fork it**
🧪 **Experiment with the architecture**
💡 **Suggest new screening modules**
🐛 **Report issues**
🚀 **Build on top of it**

---

<div align="center">

## 🩺 CareNext

### **Multimodal AI. Grounded explanations. Responsible screening.**

**[🚀 Launch CareNext](https://care-next-health-screening-platform.streamlit.app/)**

<br>

*Designed as an AI/ML portfolio and educational project — not a medical diagnostic system.*

</div>
