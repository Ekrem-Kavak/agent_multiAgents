import ollama
import time

def single_agent(question):

    start_time = time.perf_counter()

    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "system",
                "content": "Sen bir finansal analiz uzmanısın. Soruları doğru ve anlaşılır şekilde cevapla."
            },
            {
                "role": "user",
                "content": question
            }
        ],
        think=False
    )

    end_time = time.perf_counter()

    answer = response.message.content
    duration = end_time - start_time

    return answer, duration


question = input("Sorunuzu giriniz: ")

answer, duration = single_agent(question)

print("Cevap:", answer)
print(f"Yanıt süresi: {duration:.2f} saniye")