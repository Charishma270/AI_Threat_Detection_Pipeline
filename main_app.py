import streamlit as st
import cv2
import time
from vision_pipeline import process_frame
from alert_service import send_alert

# ================= PAGE =================
st.set_page_config(page_title="AI Threat Detection", layout="wide")

st.title("🚨 AI Threat Detection System")
st.markdown("Real-time pose-based threat detection using computer vision.")

status = st.empty()
cols = st.columns(3)

# ================= BUTTON =================
if st.button("🚀 Start Detection"):

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        st.error("❌ Camera not accessible")
        st.stop()

    frames = []
    status.info("🎥 Capturing frames...")

    # Capture 3 frames
    for i in range(3):
        ret, frame = cap.read()
        if ret:
            frames.append(frame)
        time.sleep(1)

    cap.release()

    # Safety check
    if len(frames) == 0:
        st.error("❌ No frames captured")
        st.stop()

    threat_votes = 0

    # ================= PROCESS =================
    for i, frame in enumerate(frames):

        result, prob = process_frame(frame)

        # Convert numpy → python float (FIX)
        prob = float(prob)

        # Clamp value (safety)
        prob = max(0.0, min(prob, 1.0))

        with cols[i]:
            st.image(frame, channels="BGR", use_container_width=True)

            if result == "Threat":
                st.error(f"🚨 Threat ({prob:.2f})")
                threat_votes += 1
            else:
                st.success(f"✅ Safe ({prob:.2f})")

            # FIXED progress bar
            st.progress(prob)

    # ================= FINAL DECISION =================
    st.divider()

    if threat_votes >= 2:
        status.error("🚨 FINAL RESULT: THREAT DETECTED")
        send_alert(threat_votes)
    else:
        status.success("🍃 FINAL RESULT: SAFE")

    st.metric("Threat Votes", threat_votes)