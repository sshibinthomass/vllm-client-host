import os
os.environ["VLLM_USE_FLASHINFER_SAMPLER"] = "0"

from vllm import LLM, SamplingParams


def main():
    llm = LLM(
        model="Qwen/Qwen2.5-1.5B-Instruct",
        dtype="float16",
        gpu_memory_utilization=0.8,
        max_model_len=4096
    )

    sampling_params = SamplingParams(
        temperature=0.7,
        max_tokens=200
    )

    outputs = llm.generate(
        ["What is reinforcement learning?"],
        sampling_params
    )

    print(outputs[0].outputs[0].text)


if __name__ == "__main__":
    main()
