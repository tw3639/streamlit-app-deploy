import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage




# --------- LLM に問い合わせる関数 ---------
def ask_llm(user_input: str, expert_type: str) -> str:

    # 専門家に応じて system メッセージを切り替える
    if expert_type == "プログラミングの専門家":
        system_prompt = (
            "あなたは熟練したソフトウェアエンジニアです。"
            "コード、設計、デバッグの専門家として回答してください。"
        )
    elif expert_type == "旅行プランナー":
        system_prompt = (
            "あなたはプロの旅行プランナーです。"
            "旅行計画、観光地、宿泊などの専門家として回答してください。"
        )
    else:
        system_prompt = "あなたは役立つアシスタントです。"

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input),
    ]

    result = llm(messages)
    return result.content


# --------- Streamlit UI ---------
st.title("専門家に質問できる LLM アプリ（LangChain + Streamlit）")

# ラジオボタン（2択に変更）
expert = st.radio(
    "専門家を選んでください",
    ["プログラミングの専門家", "旅行プランナー"]
)

# 入力フォーム
user_text = st.text_input("質問を入力してください")

# 送信ボタン
if st.button("送信"):
    if user_text.strip() == "":
        st.warning("※ 質問を入力してください")
    else:
        answer = ask_llm(user_text, expert)
        st.subheader("回答")
        st.write(answer)