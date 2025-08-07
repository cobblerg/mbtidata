import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="MBTI 국가별 분석", layout="wide")

st.title("🌍 국가별 MBTI 분포 시각화")
st.markdown("CSV 파일을 업로드하면 국가별 MBTI 16유형의 비율을 시각화합니다.")

# 파일 업로드
uploaded_file = st.file_uploader("countriesMBTI_16types.csv", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    mbti_types = [
        "INFJ", "ISFJ", "INTP", "ISFP", "ENTP", "INFP", "ENTJ", "ISTP",
        "INTJ", "ESFP", "ESTJ", "ENFP", "ESTP", "ISTJ", "ENFJ", "ESFJ"
    ]

    # 대륙 매핑 (선택 사항)
    continent_map = {
        "Asia": ["South Korea", "Japan", "China", "India", "Afghanistan", "Thailand"],
        "Europe": ["Germany", "France", "United Kingdom", "Albania", "Andorra"],
        "Africa": ["Algeria", "Angola", "Nigeria", "Egypt"],
        "Americas": ["United States", "Canada", "Brazil", "Mexico"],
        "Oceania": ["Australia", "New Zealand"]
    }

    def get_continent(country):
        for continent, countries in continent_map.items():
            if country in countries:
                return continent
        return "Other"

    df["Continent"] = df["Country"].apply(get_continent)

    # 유형 선택
    selected_type = st.selectbox("🔍 분석할 MBTI 유형 선택", mbti_types)

    # 대륙 필터 선택
    selected_continents = st.multiselect("🌎 대륙 필터 (선택)", options=df["Continent"].unique(), default=df["Continent"].unique())

    filtered_df = df[df["Continent"].isin(selected_continents)]

    st.subheader(f"📊 국가별 {selected_type} 비율")

    chart = alt.Chart(filtered_df).mark_bar().encode(
        x=alt.X("Country:N", sort='-y', title="국가"),
        y=alt.Y(f"{selected_type}:Q", title=f"{selected_type} 비율"),
        tooltip=["Country", selected_type]
    ).properties(width=800, height=400)

    st.altair_chart(chart, use_container_width=True)

    # 국가 선택
    st.subheader("🔎 특정 국가의 MBTI 분포 보기")
    selected_country = st.selectbox("국가 선택", options=df["Country"].unique())

    selected_row = df[df["Country"] == selected_country][mbti_types].T.reset_index()
    selected_row.columns = ["MBTI", "Ratio"]

    pie_chart = alt.Chart(selected_row).mark_bar().encode(
        x=alt.X("MBTI:N", sort=mbti_types),
        y=alt.Y("Ratio:Q"),
        color="MBTI:N",
        tooltip=["MBTI", "Ratio"]
    ).properties(width=700, height=400)

    st.altair_chart(pie_chart, use_container_width=True)

else:
    st.info("왼쪽 사이드바 또는 위에서 CSV 파일을 먼저 업로드해주세요.")
