
import streamlit as st
import torch
import re
from pathlib import Path
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

# Application settings
st.set_page_config(
    page_title="PhishGuard AI",
    page_icon="🛡️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "distilbert_phishing"

# Load the phishing detection model
@st.cache_resource
def load_detector():
    tokenizer = AutoTokenizer.from_pretrained(
        str(MODEL_PATH),
        local_files_only=True
    )

    model = AutoModelForSequenceClassification.from_pretrained(
        str(MODEL_PATH),
        local_files_only=True
    )

    model.eval()
    return tokenizer, model

# Detect suspicious email indicators
def find_indicators(email):
    indicators = []

    checks = {
        "Urgent or threatening language":
            r"\b(urgent|immediately|suspended|expire|act now)\b",

        "Request for sensitive information":
            r"\b(password|bank details|credit card|login credentials|otp)\b",

        "Account verification request":
            r"\b(verify your account|confirm your account|update your account)\b",

        "Suspicious links":
            r"(https?://|www\.|bit\.ly|tinyurl)"
    }

    for description, pattern in checks.items():
        if re.search(pattern, email, re.IGNORECASE):
            indicators.append(description)

    if re.search(
        r"\.(exe|zip|rar|scr|js|bat|html)\b",
        email,
        re.IGNORECASE
    ):
        indicators.append("Potentially risky attachment reference")

    return indicators

# Main interface
st.title("🛡️ PhishGuard AI")
st.subheader("AI-powered phishing email detection and cybersecurity assistant")

st.write(
    "Analyze suspicious emails and learn how to recognize "
    "common phishing techniques."
)

try:
    tokenizer, model = load_detector()
except Exception as e:
    st.error("Could not load the detection model.")
    st.error(str(e))
    st.stop()

st.markdown("### Email Analysis")

email = st.text_area(
    "Paste the email content here:",
    height=220,
    placeholder="Paste your email text..."
)

if st.button("Analyze Email", type="primary"):
    if not email.strip():
        st.warning("Please enter an email before analysis.")
    else:
        with st.spinner("Analyzing email..."):
            inputs = tokenizer(
                email,
                return_tensors="pt",
                truncation=True,
                padding=True,
                max_length=256
            )

            with torch.no_grad():
                outputs = model(**inputs)
                probabilities = torch.softmax(
                    outputs.logits, dim=1
                )[0]

            prediction = torch.argmax(probabilities).item()
            confidence = probabilities[prediction].item() * 100

            indicators = find_indicators(email)

        if prediction == 1:
            st.error("⚠️ Likely Phishing Email")
        else:
            st.success("✅ Classified as Safe Email")

        st.metric("Prediction Confidence", f"{confidence:.2f}%")

        st.caption(
            "Confidence represents the model's score for its predicted "
            "class. It does not guarantee that an email is safe."
        )

        st.markdown("### Suspicious Indicators")

        if indicators:
            for item in indicators:
                st.warning(item)
        else:
            st.info(
                "No indicators from the current checklist were detected. "
                "This does not rule out phishing."
            )

        st.markdown("### Safety Recommendation")

        if prediction == 1:
            st.write(
                "Do not click links, open unexpected attachments, "
                "or share passwords and OTPs. Verify the sender through "
                "an independent, trusted channel."
            )
        else:
            st.write(
                "No phishing classification was produced by the model, "
                "but remain cautious. Check the sender and links before "
                "taking action."
            )

# Cybersecurity assistant
st.divider()
st.markdown("### Cybersecurity Assistant")

st.write(
    "Ask questions about phishing, suspicious links, email safety "
    "and protecting your accounts."
)

question = st.text_input(
    "Ask your cybersecurity question:"
)

if st.button("Get Guidance"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        st.info(
            "Cybersecurity guidance: Never share passwords or OTPs "
            "through email links. Verify unexpected requests directly "
            "with the organization using its official website or phone "
            "number. Avoid opening unexpected attachments. Report "
            "suspicious messages to your email provider or IT team."
        )

st.caption(
    "PhishGuard AI is an educational cybersecurity assistant. "
    "Its predictions and indicators are not a guarantee of email safety."
)
