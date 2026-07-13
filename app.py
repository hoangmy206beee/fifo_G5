import streamlit as st
from fifo_simulator import fifo_page_replacement, parse_reference_string
from ui import render_header, render_input_section, render_result_table, render_summary

def main():
    render_header()
    raw_reference_input, num_frames = render_input_section()

    st.divider()

    if not raw_reference_input.strip():
        st.info("Please enter a reference string and the number of frames to start the simulation.")
        return

    reference_string, error_message = parse_reference_string(raw_reference_input)

    if error_message:
        st.error(error_message)
        return

    if not reference_string:
        st.warning("Please enter a valid reference string.")
        return

    history, fault_flags, total_faults = fifo_page_replacement(reference_string, num_frames)

    render_result_table(reference_string, history, fault_flags)

    st.divider()

    render_summary(total_faults, len(reference_string))

if __name__ == "__main__":
    main()