import os
import sys
import subprocess

def main():
    # Fix: Set environment variable to disable FlashInfer sampler to avoid missing nvcc compiler errors
    os.environ["VLLM_USE_FLASHINFER_SAMPLER"] = "0"
    
    # Command to run the vLLM OpenAI API server
    cmd = [
        sys.executable, "-m", "vllm.entrypoints.openai.api_server",
        "--model", "Qwen/Qwen2.5-1.5B-Instruct",
        "--dtype", "float16",
        "--gpu-memory-utilization", "0.8",  # Limit VRAM usage to fit 6GB card
        "--max-model-len", "4096",          # Limit context size to save KV Cache memory
        "--port", "8000"
    ]
    
    print("Starting local vLLM OpenAI-compatible API server...")
    print(f"Running: {' '.join(cmd)}")
    
    try:
        # Run the server (this is blocking and will keep running until interrupted)
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\nStopping local vLLM API server...")
    except Exception as e:
        print(f"Failed to start server: {e}")

if __name__ == "__main__":
    main()
