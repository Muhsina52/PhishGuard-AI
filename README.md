# PhishGuard AI
### An Explainable AI-Powered Phishing Email Detection and Cybersecurity Assistant

PhishGuard AI is an AI-powered application designed to detect potentially phishing emails and provide cybersecurity guidance. It combines a fine-tuned DistilBERT Transformer model with a Retrieval-Augmented Generation (RAG) based cybersecurity assistant.

## Project Objective

To develop an AI-powered application that detects potentially phishing emails using machine learning and fine-tuned Transformer models, explains suspicious indicators, and provides cybersecurity guidance through a Generative AI chatbot. The system aims to help users identify potential email threats and improve their cybersecurity awareness.

## Key Features

- **Phishing Email Detection:** Classifies email content as Safe or Likely Phishing using a fine-tuned DistilBERT model.
- **Prediction Confidence:** Displays the model's prediction confidence.
- **Suspicious Indicator Analysis:** Identifies warning signs such as urgent language, suspicious links, and requests for sensitive information using rule-based checks.
- **RAG-Based Cybersecurity Assistant:** Retrieves relevant information from cybersecurity reference documents and generates contextual answers.
- **Interactive Web Application:** Provides an easy-to-use interface built with Streamlit.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- TensorFlow / PyTorch (as used in the project workflow)
- Hugging Face Transformers
- DistilBERT
- Sentence Transformers
- FAISS
- Qwen2.5-1.5B-Instruct
- Streamlit
- Google Colab and Kaggle

## Project Architecture

1. Email text is submitted through the Streamlit application.
2. The fine-tuned DistilBERT model analyses the email and predicts whether it is Safe or Likely Phishing.
3. Rule-based checks identify suspicious indicators.
4. The user can ask cybersecurity questions through the assistant.
5. FAISS retrieves relevant knowledge chunks from the cybersecurity knowledge base.
6. The Qwen language model generates an answer using the retrieved context.

## Dataset

The phishing email dataset was obtained from Hugging Face:

[Phishing Email Dataset – zefang-liu](https://huggingface.co/datasets/zefang-liu/phishing-email-dataset)

The dataset was cleaned and prepared before model training and evaluation.

The original dataset file is not included in this repository.

## Model Performance

### TF-IDF + Logistic Regression Baseline

| Metric | Score |
|---|---:|
| Accuracy | 97.99% |
| Precision | 96.60% |
| Recall | 98.07% |
| F1-score | 97.33% |
| ROC-AUC | 99.74% |

### Fine-tuned DistilBERT

| Metric | Score |
|---|---:|
| Accuracy | 98.67% |
| Precision | 98.27% |
| Recall | 98.17% |
| F1-score | 98.22% |
| ROC-AUC | 99.92% |

The results show that DistilBERT achieved stronger overall test performance than the TF-IDF baseline on this dataset.

## RAG-Based Cybersecurity Assistant

The assistant uses publicly available cybersecurity reference information from:

- CISA phishing guidance resources.
- NIST phishing guidance.

The knowledge base was processed into 110 text chunks. Sentence Transformers generated embeddings, and FAISS was used for similarity-based retrieval.

The retrieved context is passed to Qwen2.5-1.5B-Instruct to generate cybersecurity responses.

## Repository Structure

```text
PhishGuard-AI/
│
├── app/
│   └── app.py
│
├── notebooks/
│   └── [Project notebooks]
│
├── knowledge_base/
│   └── README.md
│
├── outputs/
│   └── [Application screenshots and evaluation results]
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/PhishGuard-AI.git
cd PhishGuard-AI
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app/app.py
```

**Note:** The trained model weights and large RAG artifacts are not included in this public repository. They must be obtained separately and placed in the paths expected by the application before running it. The application also requires sufficient computing resources to load the Transformer models.

## Limitations

- Model predictions are based on patterns learned from the training dataset and may not identify every phishing attempt.
- Suspicious indicators are rule-based checks and are not direct explanations of the DistilBERT model's internal decision.
- RAG-generated responses may contain inaccuracies or unsupported information. Users should verify important cybersecurity advice against trusted sources.
- This application is an educational project and should not replace professional cybersecurity tools.

## Future Enhancements

- Improve explainability of model predictions.
- Expand the cybersecurity knowledge base.
- Add support for email attachments and URL analysis.
- Improve deployment and user authentication.
- Evaluate the system on additional phishing datasets.

## Disclaimer

PhishGuard AI is developed for educational and cybersecurity awareness purposes. It should be used as a supportive tool and not as the sole basis for security decisions.

---

**Developed as a Final Project for Data Science with Generative AI.**
