# vLLM Client-Host Playground

A lightweight, fast, and local LLM inference playground built on top of [vLLM](https://github.com/vllm-project/vllm) and managed with [uv](https://github.com/astral-sh/uv). This project provides a setup to host a local, OpenAI-compatible API server using vLLM and query it via a minimal client. It also supports direct, offline inference.

By default, this repository is configured to run the [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) model, optimized for low VRAM environments (e.g., 6GB GPU cards).

---

## 🚀 Getting Started

### Prerequisites

- **Python**: `>=3.13`
- **uv**: It is recommended to use `uv` for managing dependencies and python virtual environments.

### Installation

Clone the repository and run the following command to create a virtual environment and install all dependencies:

```bash
uv sync
```

---

## 📁 Repository Structure & File Details

Here is a breakdown of what each file in this project does:

### 1. `host.py`
- **Purpose**: Launches a local, OpenAI-compatible API server using the vLLM engine.
- **Key Details**:
  - Sets `os.environ["VLLM_USE_FLASHINFER_SAMPLER"] = "0"` to disable the FlashInfer sampler. This bypasses missing `nvcc` compiler issues often encountered on local WSL/Ubuntu configurations.
  - Launches `vllm.entrypoints.openai.api_server` via a Python subprocess.
  - Runs the `Qwen/Qwen2.5-1.5B-Instruct` model.
  - Configures optimal memory usage using `--gpu-memory-utilization 0.8` (fits 6GB cards) and `--max-model-len 4096` (saves KV Cache memory).
  - Starts the server on port `8000` (listening at `http://localhost:8000/v1/chat/completions`).

### 2. `client.py`
- **Purpose**: A client script designed to query the local API server hosted by `host.py`.
- **Key Details**:
  - Uses only Python standard library modules (`urllib.request`, `json`, `sys`), eliminating the need to install heavy SDK dependencies like `openai` or `requests` to test the API.
  - Sends requests formatted to match the OpenAI Chat Completions API format.
  - Allows you to easily test different prompts. By default, queries "What is reinforcement learning?", but accepts custom inputs via command line arguments.

### 3. `main.py`
- **Purpose**: Demonstrates offline/direct generation using the `vllm` library directly, without hosting a network API server.
- **Key Details**:
  - Directly imports and instantiates the `LLM` class and sets `SamplingParams` programmatically.
  - Uses the same GPU memory configurations and FlashInfer sampler disabling options as `host.py`.
  - Useful for batch offline generation, scripting, and offline pipelines where a local HTTP server is not required.

### 4. `pyproject.toml`
- **Purpose**: Defines the project metadata and core dependencies.
- **Key Details**:
  - Specifies python compatibility `>=3.13`.
  - Declares `vllm>=0.23.0` as the main project dependency to be resolved and managed.

### 5. `uv.lock`
- **Purpose**: Pin lockfile for the virtual environment.
- **Key Details**:
  - Tracks the exact versions of the dependency graph installed during `uv sync` to ensure reproducible builds across machines.

---

## 🛠️ Usage

Always run these commands using `uv run` to ensure you are executing them inside the correct virtual environment with the required dependencies.

### 1. Starting the Host Server (`host.py`)

Run the host server to start the OpenAI-compatible endpoint.

```bash
uv run python host.py
```

This starts the vLLM server hosting `Qwen/Qwen2.5-1.5B-Instruct` at `http://localhost:8000/v1`.

### 2. Querying the Server (`client.py`)

Once the server is running, open a new terminal window and run the client to query it.

**Default Prompt:**
```bash
uv run python client.py
```

**Custom Prompt:**
Pass your custom prompt as command-line arguments:
```bash
uv run python client.py "Explain the concept of quantum computing in simple terms."
```

### 3. Direct/Offline Inference (`main.py`)

If you want to run inference directly within a Python script without starting a separate HTTP server process, use `main.py`:

```bash
uv run python main.py
```

---

## ⚙️ Configuration & Customization

The inference parameters and model options are configured in each respective script. If you need to make changes, look for:

- **GPU Memory Optimization**:
  - `gpu_memory_utilization = 0.8`: Controls the GPU memory fraction. Set it lower if you run out of memory.
  - `max_model_len = 4096`: Limits the max context window to save KV Cache memory.
- **Model Choice**:
  - Both server and direct generator default to `Qwen/Qwen2.5-1.5B-Instruct`. You can change this to any model available on Hugging Face (e.g., `meta-llama/Llama-3-8B-Instruct`) in `host.py`, `client.py`, and `main.py`.

---

## 🔍 Troubleshooting Port Binding Issues

If you close your terminal abruptly or if the server gets orphaned, the process may continue running in the background, keeping port `8000` occupied.

When trying to run `host.py` again, you might see an error like:
```text
OSError: [Errno 98] Address already in use
```

To find and terminate the process occupying the port:

1. **Identify the Process ID (PID)** using port `8000`:
   ```bash
   lsof -i :8000
   ```
2. **Kill the Process**:
   ```bash
   kill -9 <PID>
   ```
   *Alternative (one-liner to kill the process occupying port `8000`):*
   ```bash
   kill -9 $(lsof -t -i:8000)
   ```
