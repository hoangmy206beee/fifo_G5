import streamlit as st
import pandas as pd

def fifo_page_replacement(reference_string, num_frames):
    queue_memory = []
    history = []
    fault_flags = []
    total_faults = 0

    for page in reference_string:
        if page in queue_memory:
            is_page_fault = False
        else:
            is_page_fault = True
            total_faults += 1

            if len(queue_memory) >= num_frames:
                queue_memory.pop(0) 

            queue_memory.append(page)

        snapshot = queue_memory.copy()
        while len(snapshot) < num_frames:
            snapshot.append(None)

        history.append(snapshot)
        fault_flags.append(is_page_fault)

    return history, fault_flags, total_faults

def parse_reference_string(raw_text):
    if not raw_text.strip():
        return [], None
    try:
        pages = [int(x.strip()) for x in raw_text.split(",") if x.strip() != ""]
        return pages, None
    except ValueError:
        return None, "Dữ liệu nhập không hợp lệ! Vui lòng chỉ nhập các số nguyên, cách nhau bởi dấu phẩy."

def render_header():
    st.set_page_config(page_title="Mô phỏng thuật toán FIFO", page_icon="📄", layout="wide")
    st.title(" Mô phỏng Thuật toán Thay thế Trang FIFO")
    st.divider()

def render_input_section():
    st.subheader(" Dữ liệu đầu vào")

    col1, col2 = st.columns([3, 1])

    with col1:
        reference_input = st.text_input(
            "Chuỗi tham chiếu (Reference String) - các số cách nhau bởi dấu phẩy:",
            value="",
            placeholder="Nhập chuỗi số tại đây (ví dụ: 1, 2, 3, 4)...",
            key="ref_string_input"
        )

    with col2:
        num_frames = st.number_input(
            "Số khung trang (Frames):",
            min_value=1,
            max_value=10,
            value=3,
            step=1
        )

    return reference_input, num_frames

def render_result_table(reference_string, history, fault_flags):
    st.subheader(" Bảng mô phỏng từng bước chạy")

    num_frames = len(history[0])
    columns = [f"Bước {i+1}" for i in range(len(reference_string))]
    table_data = {}
    table_data["Trang tham chiếu"] = reference_string

    for frame_index in range(num_frames):
        row_values = []
        for step_snapshot in history:
            value = step_snapshot[frame_index]
            row_values.append(str(value) if value is not None else "")
        table_data[f"Frame {frame_index + 1}"] = row_values

    fault_row = ["❌" if is_fault else "✅" for is_fault in fault_flags]
    table_data["Lỗi trang?"] = fault_row

    df = pd.DataFrame(table_data, index=columns).T

    st.dataframe(df, use_container_width=True)

def render_summary(total_faults, total_steps):
    st.subheader(" Kết quả tổng hợp")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Tổng số bước chạy", value=total_steps)
    with col2:
        st.metric(label=" Tổng số Lỗi trang (Page Faults)", value=total_faults)
    with col3:
        hit_count = total_steps - total_faults
        st.metric(label=" Số lần Trúng trang (Page Hits)", value=hit_count)

    st.success(f"###  Tổng số Lỗi trang (Page Faults) = {total_faults}")

def main():
    render_header()
    raw_reference_input, num_frames = render_input_section()

    st.divider()

    if not raw_reference_input.strip():
        st.info(" Hãy nhập chuỗi tham chiếu và số khung trang để bắt đầu mô phỏng.")
        return

    reference_string, error_message = parse_reference_string(raw_reference_input)

    if error_message:
        st.error(error_message)
        return

    if not reference_string:
        st.warning("Vui lòng nhập chuỗi tham chiếu hợp lệ.")
        return

    history, fault_flags, total_faults = fifo_page_replacement(reference_string, num_frames)

    render_result_table(reference_string, history, fault_flags)

    st.divider()

    render_summary(total_faults, len(reference_string))

if __name__ == "__main__":
    main()