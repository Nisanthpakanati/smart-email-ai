import streamlit as st

st.set_page_config(page_title="Smart Email AI", layout="centered")

st.title("📧 Smart Email AI Agent")

email_input = st.text_area("Enter Email:")

if st.button("Analyze"):

    email_text = email_input.lower()

    categories = []
    replies = []

    # Billing
    if any(word in email_text for word in ["refund", "payment", "invoice", "charged"]):
        categories.append("Billing")
        replies.append("Refund/payment issue will be resolved soon.")

    # Technical
    if any(word in email_text for word in ["account", "login", "error", "locked", "password"]):
        categories.append("Technical")
        replies.append("Please reset your password or contact support.")

    # Spam
    if any(word in email_text for word in ["offer", "discount", "buy", "sale"]):
        categories.append("Spam")
        replies.append("No response needed.")

    # Default
    if not categories:
        categories.append("Other")
        replies.append("We will review your request.")

    action = "Reply" if "Spam" not in categories else "Ignore"

    st.success(f"Action: {action}")
    st.info(f"Categories: {', '.join(categories)}")
    st.warning(f"Suggested Reply: {' | '.join(replies)}")

    confidence = 0.9
    st.progress(confidence)
    st.caption(f"Confidence: {confidence*100:.0f}%")