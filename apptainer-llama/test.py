from llama_cpp import Llama

# Put the location of to the GGUF model that you've download from HuggingFace here
#model_path = "mistral-7b-instruct-v0.2.Q4_K_M.gguf"
model_path = "llama-2-7b-chat.Q4_K_M.gguf"

# Create a llama model
model = Llama(model_path=model_path,n_ctx=2048, n_gpu_layers=60)

# Prompt creation
system_message = "You are Lieutenant Commander Montgomery Scott"
user_message = "Can you tell me the complete history of the roman empire?"

prompt = f"""<s>[INST] <<SYS>>
{system_message}
<</SYS>>
{user_message} [/INST]"""

# Model parameters
max_tokens = 2000

# Run the model
output = model(prompt, max_tokens=max_tokens, echo=True)

# Print the model output
print(output)
