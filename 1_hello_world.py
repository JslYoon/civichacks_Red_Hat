"""
Phase 1: Hello World with Ollama
This script demonstrates a simple interaction with the Llama 3.2 model running locally.
"""

from llama_index.llms.ollama import Ollama

# Initialize Ollama with llama3.2 model (60 second timeout)
llm = Ollama(model="llama3.2", request_timeout=60.0)

# Send a simple prompt
print("🤖 Asking Llama 3.2 for a programming joke...\n")
response = llm.complete("Tell me a programming joke.")

# Print the response
print(response.text)
