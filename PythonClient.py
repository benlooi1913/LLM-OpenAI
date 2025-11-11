from openai import OpenAI
import sys

# Configure to use your local DeepSeek server
client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="dummy-key"  # Some servers still require this
)

# Use streaming for real-time output
print("Sending request to model... (waiting for response)")
response = client.chat.completions.create(
    model="deepseek/deepseek-r1-0528-qwen3-8b",
    messages=[{"role": "user", "content": "Hello world"}],
    stream=True  # Enable streaming
)

# Print a starting message
print("\nResponse: ", end="", flush=True)

# Process the streaming response
for chunk in response:
    # Extract the content from the chunk
    if chunk.choices[0].delta.content is not None:
        content = chunk.choices[0].delta.content
        # Print without line break and flush to ensure it appears immediately
        print(content, end="", flush=True)

# Print a new line at the end
print("\n")