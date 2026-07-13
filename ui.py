import streamlit as st
import pandas as pd

def render_header():
    st.set_page_config(page_title="FIFO Simulation", layout="wide")
    st.title(" FIFO Simulation")
    st.divider()

def render_input_section():
    st.subheader(" Input Data")

    col1, col2 = st.columns([3, 1])

    with col1:
        reference_input = st.text_input(
            "Reference String - numbers separated by commas:",
            value="",
            placeholder="Enter the reference string here (e.g., 1, 2, 3, 4)...",
            key="ref_string_input"
        )

    with col2:
        num_frames = st.number_input(
            "Number of Frames:",
            min_value=1,
            max_value=10,
            value=3,
            step=1
        )

    return reference_input, num_frames

def render_result_table(reference_string, history, fault_flags):
    st.subheader(" Simulation Table")

    num_frames = len(history[0])
    columns = [f"Step {i+1}" for i in range(len(reference_string))]
    table_data = {}
    table_data["Reference Page"] = reference_string

    for frame_index in range(num_frames):
        row_values = []
        for step_snapshot in history:
            value = step_snapshot[frame_index]
            row_values.append(str(value) if value is not None else "")
        table_data[f"Frame {frame_index + 1}"] = row_values

    fault_row = ["NO" if is_fault else "YES" for is_fault in fault_flags]
    table_data["Page Fault?"] = fault_row

    df = pd.DataFrame(table_data, index=columns).T

    st.dataframe(df, use_container_width=True)

def render_summary(total_faults, total_steps):
    st.subheader(" Summary")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Total Steps", value=total_steps)
    with col2:
        st.metric(label="Total Page Faults", value=total_faults)
    with col3:
        hit_count = total_steps - total_faults
        st.metric(label="Total Page Hits", value=hit_count)

    st.success(f"###  Total Page Faults = {total_faults}")