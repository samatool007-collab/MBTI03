import time
import streamlit as st
from streamlit_confetti import confetti

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="🚀 꿈을 찾는 진로 탐험 퀴즈",
    page_icon="🎓",
    layout="centered"
)

# 2. 화려한 커스텀 CSS 적용 (그라데이션, 애니메이션, 카드 스타일)
st.markdown("""
    <style>
    /* 전체 배경 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #1A1A40 0%, #270082 50%, #7A0BC0 100%);
        color: #FFFFFF;
    }
    
    /* 메인 타이틀 스타일 */
    .main-title {
        font-size: 3rem !important;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(to right, #FF007F, #7928CA, #4286f4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .sub-title {
        text-align: center;
        font-size: 1.2rem;
        color: #E0E0E0;
        margin-bottom: 2rem;
    }

    /* Q&A 카드 디자인 */
    .quiz-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 20px;
    }

    /* 점수판 디자인 */
    .score-board {
        background: linear-gradient(45deg, #FF416C, #FF4B2B);
        padding: 15px;
        border-radius: 15px;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
        color: white;
        box-shadow: 0 4px 15px rgba(255, 75, 43, 0.4);
    }
    </style>
""", unsafe_allow_html=True)

# 3. 퀴즈 데이터베이스 (과목별 진로 문제)
QUIZ_DATA = {
    "💻 정보 / AI 분야": [
        {
            "question": "인공지능 모델이 데이터를 학습하고 판단을 내리도록 알고리즘을 설계하는 직업은 무엇일까요?",
            "options": ["AI 엔지니어", "웹 디자이너", "네트워크 관리자", "DBA"],
            "answer": "AI 엔지니어",
            "explanation": "AI 엔지니어는 머신러닝/딥러닝 모델을 개발하고 데이터 기반 의사결정 시스템을 만듭니다."
        },
        {
            "question": "시스템의 보안 취약점을 미리 찾아서 방어책을 마련하는 '선한 해커'를 무엇이라 부를까요?",
            "options": ["블랙햇 해커", "화이트햇 해커", "빅데이터 분석가", "클라우드 아키텍트"],
            "answer": "화이트햇 해커",
            "explanation": "화이트햇 해커는 보안 시스템을 점검하여 사이버 공격을 예방하는 전문가입니다."
        }
    ],
    "🎨 Arts & Content": [
        {
            "question": "웹사이트나 앱을 사용자가 편리하고 아름답게 사용할 수 있도록 화면을 구성하는 직업은?",
            "options": ["UI/UX 디자이너", "3D 애니메이터", "조명 감독", "컬러리스트"],
            "answer": "UI/UX 디자이너",
            "explanation": "UI/UX 디자이너는 사용자 경험(UX)과 직관적인 인터페이스(UI)를 설계합니다."
        },
        {
            "question": "게임의 세계관, 캐릭터 설정, 규칙, 스토리라인을 종합적으로 설계하는 진로는?",
            "options": ["게임 기획자", "게임 그래픽 디자이너", "게임 서버 개발자", "게임 마케터"],
            "answer": "게임 기획자",
            "explanation": "게임 기획자는 게임의 구조와 재미 요소를 총괄 기획합니다."
        }
    ],
    "🚀 과학 & 엔지니어링": [
        {
            "question": "우주선, 인공위성, 항공기 등을 연구하고 개발하는 공학 기술 분야는?",
            "options": ["항공우주 공학자", "조선 공학자", "소재 공학자", "환경 공학자"],
            "answer": "항공우주 공학자",
            "explanation": "항공우주 공학자는 비행체 및 우주 탐사 기기를 설계하고 연구합니다."
        }
    ]
}

# 4. 세션 상태 초기화
if "score" not in st.session_state:
    st.session_state.score = 0
if "current_q_idx" not in st.session_state:
    st.session_state.current_q_idx = 0
if "selected_subject" not in st.session_state:
    st.session_state.selected_subject = None
if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False

# 5. 헤더 영역
st.markdown('<div class="main-title">✨ DREAM QUIZ PARK ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">흥미진진한 퀴즈를 풀고 나의 미래 꿈을 찾아보세요! 🎯</div>', unsafe_allow_html=True)

# 6. 과목 선택 화면
if st.session_state.selected_subject is None:
    st.write("### 📌 탐험할 진로 과목을 선택하세요:")
    
    cols = st.columns(len(QUIZ_DATA))
    for idx, subject in enumerate(QUIZ_DATA.keys()):
        with cols[idx]:
            if st.button(f"{subject}", key=f"sub_{idx}", use_container_width=True):
                st.session_state.selected_subject = subject
                st.session_state.current_q_idx = 0
                st.session_state.score = 0
                st.session_state.quiz_finished = False
                st.rerun()

# 7. 퀴즈 진행 화면
else:
    subject = st.session_state.selected_subject
    questions = QUIZ_DATA[subject]
    total_qs = len(questions)

    # 상단 컨트롤바 (뒤로가기 & 점수표시)
    top_col1, top_col2 = st.columns([1, 2])
    with top_col1:
        if st.button("⬅️ 다른 과목 선택"):
            st.session_state.selected_subject = None
            st.rerun()
    with top_col2:
        st.markdown(f'<div class="score-board">🏆 CURRENT SCORE: {st.session_state.score}점</div>', unsafe_allow_html=True)

    st.write("---")

    # 퀴즈 종료 상태 처리
    if st.session_state.quiz_finished:
        st.balloons()
        confetti()
        
        st.markdown("<h1 style='text-align: center; color: #00FF66;'>🎉 축하합니다! 모든 탐험을 마쳤습니다! 🎉</h1>", unsafe_allow_html=True)
        st.markdown(f"### 🎯 최종 획득 점수: **{st.session_state.score}점** / {total_qs * 100}점")
        
        if st.session_state.score == total_qs * 100:
            st.success("🥇 완벽합니다! 당신은 이 분야의 진로 천재군요!")
            st.write("🥳 👏 🎉 🌟 🎁 🎈 💎 🚀 👑 🏆 🔥 💥 ✨ 🍾 🎊 🦄 🌈 ⚡ 🎯 🎆")
        else:
            st.info("👍 수고 많으셨습니다! 꿈을 향해 한 걸음 더 나아가세요!")

        if st.button("🔄 다시 도전하기", use_container_width=True):
            st.session_state.current_q_idx = 0
            st.session_state.score = 0
            st.session_state.quiz_finished = False
            st.rerun()

    # 퀴즈 진행 상태
    else:
        q_data = questions[st.session_state.current_q_idx]
        
        # 진행률 바
        progress = (st.session_state.current_q_idx) / total_qs
        st.progress(progress)
        st.caption(f"문제 {st.session_state.current_q_idx + 1} / {total_qs}")

        # 문제 카드 출력
        st.markdown(f"""
        <div class="quiz-card">
            <h2>Q{st.session_state.current_q_idx + 1}. {q_data['question']}</h2>
        </div>
        """, unsafe_allow_html=True)

        # 라디오 버튼으로 보기 선택
        user_choice = st.radio("정답을 선택하세요:", q_data["options"], key=f"q_{st.session_state.current_q_idx}")

        if st.button("🔥 정답 제출하기", use_container_width=True):
            if user_choice == q_data["answer"]:
                # --- 정답 효과 (이모지 폭탄 + 컨페티) ---
                confetti()
                st.session_state.score += 100
                
                # 시각 효과용 이모지 대량 출력
                st.markdown("<h1 style='text-align:center;'>🎉🥳💥✨🚀💎👑🤩👏🍾🎆🥳🎉</h1>", unsafe_allow_html=True)
                st.success("🎯 정답입니다! +100점을 획득하셨습니다!")
                st.info(f"💡 **해설:** {q_data['explanation']}")
                
                time.sleep(2)
            else:
                # --- 오답 효과 ---
                st.error(f"❌ 아쉽네요! 정답은 **[{q_data['answer']}]** 입니다.")
                st.info(f"💡 **해설:** {q_data['explanation']}")
                time.sleep(2)

            # 다음 문제로 이동 또는 완료
            if st.session_state.current_q_idx + 1 < total_qs:
                st.session_state.current_q_idx += 1
            else:
                st.session_state.quiz_finished = True
            st.rerun()
