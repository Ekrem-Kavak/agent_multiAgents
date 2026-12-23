import ollama

response = ollama.chat(
      model = "qwen3:4b",
      messages = [
          {
          "role": "user",
          "content": "1000'in 10'da 1'i kaçtır?"
          }
      ],        
      think  = False     
)

print(response.message.content)

