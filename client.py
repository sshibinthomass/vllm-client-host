import json
import urllib.request
import sys

def main():
    url = "http://localhost:8000/v1/chat/completions"
    headers = {"Content-Type": "application/json"}
    
    prompt = "What is reinforcement learning?"
    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
        
    print(f"Sending prompt to local vLLM server: '{prompt}'...")
    
    data = {
        "model": "Qwen/Qwen2.5-1.5B-Instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 200,
        "temperature": 0.7
    }

    req = urllib.request.Request(
        url, 
        data=json.dumps(data).encode("utf-8"), 
        headers=headers,
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode("utf-8"))
            print("\nResponse:")
            print(res_data["choices"][0]["message"]["content"])
    except Exception as e:
        print(f"\nError: {e}")
        print("Please make sure the vLLM server is running at http://localhost:8000")

if __name__ == "__main__":
    main()
