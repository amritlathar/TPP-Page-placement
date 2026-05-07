import streamlit as st

from tracer import synthetic_trace
from simulator import TPPSimulator
from metrics import compute_metrics
from visualizer import plot_results

st.title("TPP Trace-Driven Simulator")

st.write(
    "Transparent Page Placement for CXL-enabled tiered memory"
)

trace_size = st.slider(
    "Trace Length",
    1000,
    50000,
    10000
)

if st.button("Run Simulation"):

    trace = synthetic_trace(trace_size)

    sim = TPPSimulator()

    sim.run_trace(trace)

    metrics = compute_metrics(sim)

    st.subheader("Simulation Metrics")

    st.write(metrics)

    plot_results(metrics)

    st.image("reports/memory_traffic.png")