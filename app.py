
import streamlit as st
import pandas as pd
from pathlib import Path
from experiment import run_single_agent, run_multi_agent

st.set_page_config(
    page_title="Financial Multi-Agent Lab",
    page_icon="📊",
    layout="wide"
)

st.title("Financial Multi-Agent Lab")
st.caption("Single-Agent vs Multi-Agent LLM Performance")

st.sidebar.header("Model Bilgileri")
st.sidebar.write("Model: Qwen3:4b")
st.sidebar.write("Platform: Ollama")
st.sidebar.write("Single Agent: 1 ajan")
st.sidebar.write("Multi Agent: 3 ajan")

tab1, tab2 = st.tabs([
    "📊 Deney Sonuçları",
    "🤖 Canlı Karşılaştırma"
])

with tab1:
    st.header("Performans Analizi")

    files = ["results.csv", "results_advanced.csv"]
    available = [f for f in files if Path(f).exists()]

    if available:
        selected = st.selectbox("Deney seçiniz", available)

        if st.button("Sonuçları Yenile"):
            st.rerun()

        try:
            df = pd.read_csv(selected)
        except (pd.errors.EmptyDataError, pd.errors.ParserError):
            df = pd.DataFrame()

        if not df.empty:
            df["total_tokens"] = (
                df["input_tokens"] + df["output_tokens"]
            )

            summary = df.groupby("system").agg(
                avg_duration=("duration", "mean"),
                avg_tokens=("total_tokens", "mean")
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Soru Sayısı", df["question_id"].nunique())
            col2.metric("Deney Sonucu", len(df))
            col3.metric("Toplam Token", f"{df['total_tokens'].sum():,}")

            left, right = st.columns(2)

            with left:
                st.subheader("Ortalama Süre (sn)")
                st.bar_chart(summary["avg_duration"])

            with right:
                st.subheader("Ortalama Token")
                st.bar_chart(summary["avg_tokens"])

            st.subheader("Soru Bazında Yanıt Süresi")

            comparison = df.pivot_table(
                index="question_id",
                columns="system",
                values="duration"
            )

            st.bar_chart(comparison)

            st.subheader("Detaylı Deney Sonuçları")
            st.dataframe(df)

        else:
            st.info("Deney sonuçları bekleniyor.")

    else:
        st.warning("Sonuç dosyası bulunamadı.")

with tab2:
    st.header("Finansal Soru Analizi")

    question = st.text_area(
        "Finansal sorunuzu giriniz",
        height=150
    )

    ready = st.checkbox("Arka plandaki deney tamamlandı.")

    if st.button("Ajanları Karşılaştır", disabled=not ready):
        if question.strip():

            with st.spinner("Tek ajan çalışıyor..."):
                single = run_single_agent(question)

            with st.spinner("Çoklu ajan çalışıyor..."):
                multi = run_multi_agent(question)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Single Agent")
                st.metric("Süre", f"{single['duration']:.2f} sn")
                st.metric(
                    "Toplam Token",
                    single["input_tokens"] + single["output_tokens"]
                )
                st.write(single["answer"])

            with col2:
                st.subheader("Multi Agent")
                st.metric("Süre", f"{multi['duration']:.2f} sn")
                st.metric(
                    "Toplam Token",
                    multi["input_tokens"] + multi["output_tokens"]
                )
                st.write(multi["answer"])

            with st.expander("Analist Ajanın Cevabı"):
                st.write(multi["analyst_answer"])

            with st.expander("Denetçi Ajanın Cevabı"):
                st.write(multi["reviewer_answer"])

        else:
            st.warning("Lütfen bir soru giriniz.")
