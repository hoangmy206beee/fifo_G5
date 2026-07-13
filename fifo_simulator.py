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
        return None, "Invalid input! Enter integers only, separated by commas."