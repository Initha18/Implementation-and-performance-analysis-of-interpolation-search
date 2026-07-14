import streamlit as st
import time
import random
import pandas as pd


# -----------------------------
# Interpolation Search
# -----------------------------
def interpolation_search(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        if arr[high] == arr[low]:
            break

        pos = low + int(
            ((target - arr[low]) * (high - low))
            / (arr[high] - arr[low])
        )

        if arr[pos] == target:
            return pos, comparisons
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1, comparisons


# -----------------------------
# Binary Search
# -----------------------------
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Search Algorithm Comparison", layout="wide")

st.title("🔍 Interpolation Search vs Binary Search")
st.write("Compare the performance of Interpolation Search and Binary Search.")

# User Input
size = st.slider("Array Size", 100, 100000, 10000, step=100)

arr = sorted(random.sample(range(size * 10), size))

target = st.number_input(
    "Enter Target Value",
    min_value=min(arr),
    max_value=max(arr),
    value=arr[size // 2],
)

if st.button("Run Search"):

    # Interpolation Search
    start = time.perf_counter()
    idx_is, comp_is = interpolation_search(arr, target)
    is_time = (time.perf_counter() - start) * 1000

    # Binary Search
    start = time.perf_counter()
    idx_bs, comp_bs = binary_search(arr, target)
    bs_time = (time.perf_counter() - start) * 1000

    st.subheader("Search Results")

    col1, col2 = st.columns(2)

    with col1:
        st.success("Interpolation Search")
        st.write(f"**Index:** {idx_is}")
        st.write(f"**Comparisons:** {comp_is}")
        st.write(f"**Execution Time:** {is_time:.6f} ms")

    with col2:
        st.info("Binary Search")
        st.write(f"**Index:** {idx_bs}")
        st.write(f"**Comparisons:** {comp_bs}")
        st.write(f"**Execution Time:** {bs_time:.6f} ms")

    df = pd.DataFrame({
        "Algorithm": ["Interpolation Search", "Binary Search"],
        "Time (ms)": [is_time, bs_time],
        "Comparisons": [comp_is, comp_bs]
    })

    st.subheader("Performance Comparison")
    st.dataframe(df, use_container_width=True)

    st.bar_chart(df.set_index("Algorithm")[["Time (ms)", "Comparisons"]])

# -----------------------------
# Automatic Performance Analysis
# -----------------------------
st.subheader("Performance Analysis")

if st.button("Run Benchmark"):

    sizes = [1000, 5000, 10000, 50000, 100000]
    results = []

    for s in sizes:
        arr = sorted(random.sample(range(s * 10), s))
        target = arr[random.randint(0, s - 1)]

        start = time.perf_counter()
        for _ in range(100):
            _, comp_is = interpolation_search(arr, target)
        is_time = (time.perf_counter() - start) / 100 * 1000

        start = time.perf_counter()
        for _ in range(100):
            _, comp_bs = binary_search(arr, target)
        bs_time = (time.perf_counter() - start) / 100 * 1000

        results.append([
            s,
            is_time,
            bs_time,
            comp_is,
            comp_bs
        ])

    benchmark_df = pd.DataFrame(
        results,
        columns=[
            "Array Size",
            "Interpolation Time (ms)",
            "Binary Time (ms)",
            "Interpolation Comparisons",
            "Binary Comparisons"
        ]
    )

    st.dataframe(benchmark_df, use_container_width=True)

    st.line_chart(
        benchmark_df.set_index("Array Size")[
            ["Interpolation Time (ms)", "Binary Time (ms)"]
        ]
    )

    st.line_chart(
        benchmark_df.set_index("Array Size")[
            ["Interpolation Comparisons", "Binary Comparisons"]
        ]
    )
