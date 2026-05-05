# Hierarchical Entity Resolution & Data Profiling Engine

A high-precision data cleansing tool designed to identify and resolve textual variations within specific data "silos" or clusters. This engine is specifically optimized for scenarios where you need to deduplicate entries that share a common attribute (e.g., resolving product name variations within the same Brand ID).

## 🧠 The Logic: Two-Step Intra-Cluster Matching

Standard fuzzy matching often creates "false positives" by merging similar names that actually belong to different entities. This engine solves that by using a **two-step hierarchical approach**:

1.  **Step 1 (Clustering):** The engine groups data based on a user-defined **Traceback Column** (e.g., Brand Code or Category ID).
2.  **Step 2 (Intra-Cluster Resolution):** It reruns a modified fuzzy matching script *exclusively within those clusters*. This identifies precise variations among similar groups while ensuring that names from different clusters never accidentally overlap.

## 🚀 Key Features

* **Hierarchical Fuzzy Matching:** Uses `token_sort_ratio` to find matches regardless of word order (e.g., "IPA Beer" vs "Beer IPA").
* **Alphabetical Filtering:** A built-in feature to process data in chunks (e.g., 'A-F', 'G-M'). This is essential for managing memory when working with massive datasets.
* **Consolidated Reporting:** Unlike traditional tools that output thousands of rows, this engine outputs **exactly one row per cluster**, listing all variations, affected row counts, and original Excel row numbers for easy auditing.
* **Automated EDA:** Integrated `Sweetviz` support to generate a full visual data health report (`Sweetviz_Report.html`) before you begin cleaning.
* **Interactive UI:** A Tkinter-based interface for easy file selection and column mapping.


## 🛠️ Project Structure

| File | Role |
| :--- | :--- |
| `main.py` | The application entry point. Manages the workflow and coordinates between the UI and the logic engine. |
| `data_loader.py` | Handles robust file ingestion (CSV/Excel) and the interactive configuration GUI. |
| `results.py` | The core engine. Contains the Hierarchical Fuzzy Logic, Alphabet Filter, and Reporting modules. |

## ⚙️ Installation

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/yourusername/intra-cluster-resolution.git
    cd intra-cluster-resolution
    ```

2.  **Install Dependencies:**
    ```bash
    pip install pandas sweetviz fuzzywuzzy python-Levenshtein matplotlib openpyxl
    ```

---

## 🚦 How to Use

1.  **Launch the Tool:**
    ```bash
    python main.py
    ```
2.  **Select Your File:** Use the file browser to select your CSV or Excel dataset.
3.  **Configure the Engine:**
    * **Target Column:** The text field you want to deduplicate (e.g., `Product Name`).
    * **Traceback Column:** The ID field used to group the data (e.g., `Brand ID`).
    * **Alphabet Filter:** (Optional) Enter a range like `A-F` to process only those records.
4.  **Review Results:** Open `Intra_Cluster_Analysis.csv` to see the grouped variations and row references.

---

## 📊 Output Artifacts

* **`Intra_Cluster_Analysis.csv`**: The primary intelligence report. It provides the "Traceback" ID, a list of all variations found, and the specific row numbers in your original file where they occur.
* **`Sweetviz_Report.html`**: A comprehensive dashboard showing the statistical distribution of your data.
* **`Fuzzy_Impact_Histogram.png`**: A visualization showing the effectiveness of the clustering (Total Rows vs. Resolved Entities).

---

> **Note:** This tool is built following the **Open/Closed Principle (OCP)**, making it easy to add new file loaders or matching algorithms without modifying the core execution flow.
