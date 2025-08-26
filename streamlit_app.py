import streamlit as st
import random

st.title("✨ MBTI 연예인 매칭 테스트 ✨")

# 질문 7개
questions = {
    "E1": "새로운 사람을 만나는 게 즐겁다?",
    "E2": "혼자 있는 시간이 필요하다?",
    "N1": "현실적 사실보다 가능성을 더 자주 본다?",
    "N2": "규칙과 절차보다 새로운 아이디어가 중요하다?",
    "T1": "결정을 내릴 때 감정보다 논리를 따른다?",
    "T2": "다른 사람의 감정을 잘 공감하는 편이다?",
    "J": "계획대로 하는 걸 좋아한다?"
}

answers = {}

st.header("질문에 답해주세요 👇")
for key, q in questions.items():
    choice = st.radio(q, ["예", "아니오"], key=key)
    answers[key] = choice

if st.button("결과 보기"):
    # MBTI 계산
    e_score = (answers["E1"] == "예") + (answers["E2"] == "아니오")
    mbti = "E" if e_score >= 1 else "I"

    n_score = (answers["N1"] == "예") + (answers["N2"] == "예")
    mbti += "N" if n_score >= 1 else "S"

    t_score = (answers["T1"] == "예") + (answers["T2"] == "아니오")
    mbti += "T" if t_score >= 1 else "F"

    mbti += "J" if answers["J"] == "예" else "P"

    st.success(f"당신의 MBTI는 {mbti} 입니다!")

    # MBTI별 연예인 3명 매핑
    celeb_map = {
        "ISTJ": ["정우성", "디오(엑소)", "신비(여자친구)"],
        "ISFJ": ["박보검", "수지", "진(방탄소년단)"],
        "INFJ": ["태연", "공유", "진영(갓세븐)"],
        "INTJ": ["아이유", "RM(방탄소년단)", "손예진"],
        "ISTP": ["김우빈", "현아", "이광수"],
        "ISFP": ["제니(블랙핑크)", "강다니엘", "이효리"],
        "INFP": ["정국(방탄소년단)", "아린(오마이걸)", "수호(엑소)"],
        "INTP": ["조승우", "세훈(엑소)", "탑(빅뱅)"],
        "ESTP": ["지드래곤", "이승기", "다현(트와이스)"],
        "ESFP": ["유재석", "화사", "카이(엑소)"],
        "ENFP": ["유노윤호", "박나래", "장원영"],
        "ENTP": ["이효리", "헨리", "은지원"],
        "ESTJ": ["김연아", "나연(트와이스)", "차은우"],
        "ESFJ": ["유리(소녀시대)", "이승기", "강호동"],
        "ENFJ": ["수호(엑소)", "도영(NCT)", "송혜교"],
        "ENTJ": ["송중기", "전지현", "지민(방탄소년단)"]
    }

    celebs = celeb_map.get(mbti, ["아직 등록되지 않은 연예인"])
    chosen = random.choice(celebs)
    st.write(f"👉 당신과 같은 MBTI를 가진 연예인은 **{chosen}** 🎉")