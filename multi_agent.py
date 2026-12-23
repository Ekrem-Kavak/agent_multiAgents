import ollama
import time


def call_agent(role, prompt):
    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {"role": "system", "content": role},
            {"role": "user", "content": prompt}
        ],
        think=False
    )
    return response.message.content


question = input("Sorunuzu giriniz: ")

start_time = time.perf_counter()


# 1. Analist ajanı

analyst_role = """
Sen finansal analiz uzmanısın.
Soruyu çöz, varsayımlarını ve hesap
adımlarını kısaca göster.
"""

analyst_answer = call_agent(analyst_role, question)

print("Analist:", analyst_answer)


# 2. Denetçi ajanı

reviewer_role = """
Sen bir finansal denetim uzmanısın.
Analistin cevabını incele.
Hesaplamaları, varsayımları ve finansal
mantığı kontrol et.
Hatalar varsa tespit et ve düzelt.
"""

reviewer_prompt = f"""
Orijinal soru: {question}

Analistin cevabı: {analyst_answer}
"""

reviewer_answer = call_agent(
    reviewer_role, reviewer_prompt
)

print("Denetçi:", reviewer_answer)


# 3. Karar ajanı

decision_role = """
Sen kıdemli bir finansal analiz uzmanısın.
Analistin cevabını ve denetçinin değerlendirmesini incele.
Varsa hataları düzelt.
En doğru ve gerekçelendirilmiş nihai cevabı ver.
"""

decision_prompt = f"""
Orijinal soru: {question}

Analistin cevabı: {analyst_answer}

Denetçinin değerlendirmesi: {reviewer_answer}
"""

decision_answer = call_agent(
    decision_role, decision_prompt
)

print("Nihai cevap:", decision_answer)


# 4. Toplam süre ölçümü

end_time = time.perf_counter()

duration = end_time - start_time

print(f"Toplam yanıt süresi: {duration:.2f} saniye")