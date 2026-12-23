import ollama
import time
import csv
from questions_advanced import questions

MODEL = 'qwen3:4b'

def call_agent(role, prompt):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": role},
            {"role": "user", "content": prompt}
        ],
        think=False
    )

    return {
        "answer": response.message.content,
        "input_tokens": response.prompt_eval_count or 0,
        "output_tokens": response.eval_count or 0
    }


def run_single_agent(question):
    role = """
    Sen bir finansal analiz uzmanısın.
    Soruyu çöz, varsayımlarını ve hesap
    adımlarını kısaca göster.
    """

    start_time = time.perf_counter()

    result = call_agent(role, question)

    duration = time.perf_counter() - start_time

    return {
        "answer": result["answer"],
        "duration": duration,
        "input_tokens": result["input_tokens"],
        "output_tokens": result["output_tokens"]
    }


def run_multi_agent(question):

    start_time = time.perf_counter()

    # 1. Analist ajanı
    analyst_role = """
    Sen bir finansal analiz uzmanısın.
    Soruyu çöz, varsayımlarını ve hesap
    adımlarını kısaca göster.
    """

    analyst = call_agent(analyst_role, question)

    # 2. Denetçi ajanı
    reviewer_role = """
    Sen bir finansal denetim uzmanısın.
    Hesaplamaları ve varsayımları kontrol et.
    Hataları tespit et ve düzelt.
    """

    reviewer_prompt = f"""
    Soru: {question}
    Analistin cevabı: {analyst['answer']}
    """

    reviewer = call_agent(
        reviewer_role, reviewer_prompt
    )

    # 3. Karar ajanı
    decision_role = """
    Sen kıdemli bir finansal analiz uzmanısın.
    Analistin ve denetçinin cevaplarını incele.
    En doğru nihai cevabı ver.
    """

    decision_prompt = f"""
    Soru: {question}
    Analist: {analyst['answer']}
    Denetçi: {reviewer['answer']}
    """

    decision = call_agent(
        decision_role, decision_prompt
    )

    duration = time.perf_counter() - start_time

    return {
        "answer": decision["answer"],
        "duration": duration,
        "input_tokens": sum(
            x["input_tokens"]
            for x in [analyst, reviewer, decision]
        ),
        "output_tokens": sum(
            x["output_tokens"]
            for x in [analyst, reviewer, decision]
        ),
        "analyst_answer": analyst["answer"],
        "reviewer_answer": reviewer["answer"]
    }


def run_experiment():

    with open("results.csv", "w",
              newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        writer.writerow([
            "question_id",
            "difficulty",
            "category",
            "system",
            "expected_answer",
            "unit",
            "model_answer",
            "duration",
            "input_tokens",
            "output_tokens",
            "analyst_answer",
            "reviewer_answer"
        ])

        for q in questions:

            for system, runner in [
                ("Single Agent", run_single_agent),
                ("Multi Agent", run_multi_agent)
            ]:

                print(f"Soru {q['id']} - {system}")

                result = runner(q["question"])

                writer.writerow([
                    q["id"],
                    q["difficulty"],
                    q["category"],
                    system,
                    q["expected_answer"],
                    q["unit"],
                    result["answer"],
                    round(result["duration"], 2),
                    result["input_tokens"],
                    result["output_tokens"],
                    result.get("analyst_answer", ""),
                    result.get("reviewer_answer", "")
                ])

                file.flush()

                print(f"Süre: {result['duration']:.2f} sn")

    print("Deney tamamlandı: results.csv")


if __name__ == "__main__":
    run_experiment()