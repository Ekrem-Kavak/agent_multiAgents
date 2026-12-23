import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Veri setlerini birleştir

basic = pd.read_csv("results.csv")
advanced = pd.read_csv("results_advanced.csv")

basic["experiment"] = "Basic"
advanced["experiment"] = "Advanced"

df = pd.concat([basic, advanced], ignore_index=True)

df["total_tokens"] = (
    df["input_tokens"] + df["output_tokens"]
)

# 2. İncelenen nihai model cevapları
# Sıralama: Single Agent, Multi Agent

answers = {
    1: (1200, 1200),
    2: (39, 39),
    3: (125, 125),
    4: (3.17, 3.17),
    5: (-6000000, -6000000),
    6: (66692.52, 66692.52),
    7: (37.52, 37.52),
    8: (101, 101),
    9: (-16200000, -16200000),
    10: (8.4, 8.4),
    11: (8000000, 16000000),
    12: (9300000, 9300000),
    13: (841111, 841106),
    14: (16600000, 16600000),
    15: (22500000, 22500000)
}

def evaluate(row):

    index = 0 if row["system"] == "Single Agent" else 1

    actual = answers[row["question_id"]][index]
    expected = row["expected_answer"]

    if row["unit"] == "%":
        tolerance = 0.01
    else:
        tolerance = max(0.01, abs(expected) * 0.0001)

    return int(abs(actual - expected) <= tolerance)


df["correct"] = df.apply(evaluate, axis=1)

# 3. Genel performans analizi

summary = df.groupby("system").agg(
    accuracy=("correct", "mean"),
    avg_duration=("duration", "mean"),
    avg_input_tokens=("input_tokens", "mean"),
    avg_output_tokens=("output_tokens", "mean"),
    avg_total_tokens=("total_tokens", "mean"),
    total_tokens=("total_tokens", "sum")
)

summary["accuracy"] *= 100

print("\nGENEL PERFORMANS ANALİZİ")
print(summary.round(2).to_string())

# 4. Zorluk bazında analiz

difficulty = df.groupby(
    ["difficulty", "system"]
).agg(
    accuracy=("correct", "mean"),
    avg_duration=("duration", "mean"),
    avg_tokens=("total_tokens", "mean")
)

difficulty["accuracy"] *= 100

print("\nZORLUK BAZINDA ANALİZ")
print(difficulty.round(2).to_string())

# 5. Grafik klasörü

Path("charts").mkdir(exist_ok=True)

def save_chart(data, title, ylabel, filename):

    ax = data.plot(
        kind="bar",
        figsize=(10, 6),
        color=["#E67E22", "#3498DB"]
    )

    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=0)
    ax.grid(axis="y", alpha=0.25)

    plt.tight_layout()
    plt.savefig(
        f"charts/{filename}",
        dpi=300
    )
    plt.close()

# 6. Genel doğruluk grafiği

save_chart(
    summary["accuracy"],
    "Accuracy Comparison",
    "Accuracy (%)",
    "accuracy.png"
)

# 7. Ortalama yanıt süresi

save_chart(
    summary["avg_duration"],
    "Average Response Time",
    "Seconds",
    "response_time.png"
)

# 8. Token tüketimi

save_chart(
    summary["avg_total_tokens"],
    "Average Token Consumption",
    "Tokens",
    "token_consumption.png"
)

# 9. Soru bazında yanıt süresi

question_time = df.pivot_table(
    index="question_id",
    columns="system",
    values="duration"
)

save_chart(
    question_time,
    "Response Time by Question",
    "Seconds",
    "question_comparison.png"
)

# 10. Zorluk bazında doğruluk

save_chart(
    difficulty["accuracy"].unstack(),
    "Accuracy by Difficulty",
    "Accuracy (%)",
    "difficulty_accuracy.png"
)

# 11. Zorluk bazında yanıt süresi

save_chart(
    difficulty["avg_duration"].unstack(),
    "Response Time by Difficulty",
    "Seconds",
    "difficulty_time.png"
)

# 12. Sonuçları kaydet

df.to_csv(
    "final_results.csv",
    index=False,
    encoding="utf-8-sig"
)

summary.to_csv("summary.csv")
difficulty.to_csv("difficulty_summary.csv")

print("\nAnaliz tamamlandı.")
print("Grafikler charts klasörüne kaydedildi.")