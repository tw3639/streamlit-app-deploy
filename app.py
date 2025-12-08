import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# ------------------------------
# Secrets から API キーを取得
# ------------------------------
api_key = st.secrets["OPENAI_API_KEY"]

# --------- LLM に問い合わせる関数 ---------
def ask_llm(user_input: str, expert_type: str) -> str:

    # 専門家に応じて system メッセージを作成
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

    # ChatOpenAI を初期化
    llm = ChatOpenAI(model_name="gpt-4o-mini", openai_api_key=api_key, temperature=0)

    # SystemMessage と HumanMessage を使う
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]

    # generate でメッセージを渡す
    response = llm.generate([messages])

    # 最初の生成テキストを取得
    answer = response.generations[0][0].text

    return answer

# --------- Streamlit UI ---------
st.title("専門家に質問できる LLM アプリ（LangChain + Streamlit）")

# ラジオボタン（専門家選択）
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


