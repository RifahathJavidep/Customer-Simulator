import streamlit as st
import subprocess
import threading
import queue
import time
import re
from datetime import datetime

st.set_page_config(page_title="Compliance Testing Dashboard", layout="wide")

st.title("💬 Hospital Debt Collection Bot – Compliance Testing Suite")
st.markdown("Monitor live test execution, compliance outcomes, and key metrics below.")

# --- Layout Columns ---
col1, col2 = st.columns([3, 1])

log_placeholder = col1.empty()
metrics_placeholder = col2.container()

# --- Live Log Queue ---
log_queue = queue.Queue()

def run_tests_live():
    """Run the Python simulation script and stream output to UI"""
    process = subprocess.Popen(
        ["python", "run_all_tests.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )

    for line in process.stdout:
        log_queue.put(line)

    process.stdout.close()
    process.wait()
    log_queue.put(None)  # signal completion


# --- Background Thread for Live Streaming ---
if st.button("▶️ Start Compliance Testing"):
    st.session_state["start_time"] = time.time()
    threading.Thread(target=run_tests_live, daemon=True).start()
    st.session_state["running"] = True
    st.session_state["logs"] = ""
    st.session_state["pass_count"] = 0
    st.session_state["fail_count"] = 0

if st.session_state.get("running", False):
    log_container = st.empty()
    while True:
        try:
            line = log_queue.get(timeout=0.1)
        except queue.Empty:
            continue
        if line is None:
            break

        # Append line to logs
        st.session_state["logs"] += line

        # --- Parse results dynamically ---
        if "Test Result: PASS" in line:
            st.session_state["pass_count"] += 1
        elif "Test Result: FAIL" in line:
            st.session_state["fail_count"] += 1

        # --- Update Dashboard Live ---
        log_placeholder.code(st.session_state["logs"], language="text")

        # --- Metrics ---
        metrics_placeholder.metric("✅ Passed", st.session_state["pass_count"])
        metrics_placeholder.metric("❌ Failed", st.session_state["fail_count"])
        elapsed = time.time() - st.session_state["start_time"]
        metrics_placeholder.metric("⏱ Duration (s)", f"{elapsed:.1f}")

        time.sleep(0.05)

    st.success("🎉 All tests completed!")
    st.session_state["running"] = False

elif "logs" in st.session_state:
    log_placeholder.code(st.session_state["logs"], language="text")
    metrics_placeholder.metric("✅ Passed", st.session_state["pass_count"])
    metrics_placeholder.metric("❌ Failed", st.session_state["fail_count"])
    elapsed = time.time() - st.session_state.get("start_time", time.time())
    metrics_placeholder.metric("⏱ Duration (s)", f"{elapsed:.1f}")
