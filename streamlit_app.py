import streamlit as st
import pandas as pd
from simulator import Simulator

st.title("📈 HFT Simulator (Stable Version)")

# Sliders (user controls)
spread = st.slider("Spread", 0.1, 5.0, 1.0)
volatility = st.slider("Volatility", 0.001, 0.05, 0.01)
steps = st.slider("Simulation Steps", 10, 500, 100)

# Run button
if st.button("Run Simulation"):
    sim = Simulator(spread=spread, volatility=volatility, steps=steps)
    prices = sim.run()

    # Convert to DataFrame
    df = pd.DataFrame({"Price": prices})

    # Debug safety checks
    if df.empty:
        st.error("No data generated")
    elif df["Price"].isnull().any():
        st.error("Invalid values in data")
    else:
        st.line_chart(df)