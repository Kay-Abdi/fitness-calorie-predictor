import streamlit as st
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

model = joblib.load("calorie_model.pkl")

# ---- Page Config ----
st.set_page_config(page_title="Calorie Burn Predictor", page_icon="🔥", layout="centered")

st.title("🔥 Calorie Burn Predictor")
st.markdown(
    """
    Enter your **workout details** below and get an instant estimate 
    of your calories burned.  
    Simple. Fast. Science-backed 💪
    """
)

with st.container():
    st.subheader("📋 Workout Inputs")
    col1, col2 = st.columns(2)
    with col1:
        duration = st.number_input("⏱️ Duration (minutes)", min_value=1, step=1, value=30)
    with col2:
        hr = st.number_input("❤️ Avg Heart Rate (bpm)", min_value=40, step=1, value=120)

if st.button("🚀 Predict Calories"):
    X = np.array([[duration, hr]])
    prediction = model.predict(X)
    st.success(f"🔥 Estimated Calories Burned: **{prediction[0]:.2f} kcal**")

    # Context message
    st.markdown(
        f"""
        ✅ Based on **{duration} min** workout at **{hr} bpm**  
        📊 Model trained on real workout data  
        """
    )

    st.subheader("📈 How Heart Rate Affects Calories")
    hr_values = np.arange(80, 181, 5)  # HR range 80–180
    preds = [model.predict(np.array([[duration, h]]))[0] for h in hr_values]

    df_plot = pd.DataFrame({"Heart Rate (bpm)": hr_values, "Calories Burned": preds})

    fig, ax = plt.subplots()
    ax.plot(df_plot["Heart Rate (bpm)"], df_plot["Calories Burned"], marker="o")
    ax.axvline(x=hr, color="red", linestyle="--", label=f"Your HR: {hr}")
    ax.set_xlabel("Heart Rate (bpm)")
    ax.set_ylabel("Calories Burned (kcal)")
    ax.set_title(f"Calories vs Heart Rate for {duration} min workout")
    ax.legend()

    st.pyplot(fig)

st.markdown("---")
st.caption("Built with ❤️ using Streamlit & scikit-learn")
