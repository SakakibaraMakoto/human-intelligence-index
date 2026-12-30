
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ==========================================
# ページ設定
# ==========================================
st.set_page_config(
    page_title="あなたの脳力診断",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# デザイン
# ==========================================
st.markdown("""
<style>
    .main-title {
        font-size: 42px;
        font-weight: 800;
        letter-spacing: -1px;
        color: #253858;
    }
    .sub-title {
        color: #718096;
        font-size: 17px;
    }
    .section-title {
        font-size: 24px;
        font-weight: 700;
        margin-top: 20px;
    }
    .result-card {
        background: #f1f5f9;
        padding: 22px;
        border-radius: 14px;
        margin-bottom: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 問題データ：認知能力 20問
# ==========================================
cognitive_questions = [
    {
        "category": "論理的思考",
        "q": "すべてのAはBです。すべてのBはCです。このとき必ず正しいものは？",
        "options": ["すべてのCはA", "すべてのAはC", "一部のAはCではない", "AとCは無関係"],
        "answer": 1
    },
    {
        "category": "論理的思考",
        "q": "3、6、12、24、48、次に来る数字は？",
        "options": ["72", "84", "96", "108"],
        "answer": 2
    },
    {
        "category": "論理的思考",
        "q": "AさんはBさんより背が高い。BさんはCさんより背が高い。最も背が高いのは？",
        "options": ["Aさん", "Bさん", "Cさん", "判断できない"],
        "answer": 0
    },
    {
        "category": "論理的思考",
        "q": "すべての鳥が飛べるわけではない。この文から確実に言えることは？",
        "options": ["鳥は一羽も飛べない", "飛べない鳥が存在する", "すべての鳥が飛べる", "鳥以外は飛べない"],
        "answer": 1
    },
    {
        "category": "論理的思考",
        "q": "AならばBである。Bではないことが分かった。必ず言えることは？",
        "options": ["Aである", "Aではない", "Bである", "判断できない"],
        "answer": 1
    },
    {
        "category": "言語理解",
        "q": "「慎重」の反対に最も近い言葉は？",
        "options": ["冷静", "大胆", "丁寧", "正確"],
        "answer": 1
    },
    {
        "category": "言語理解",
        "q": "「医師：病院」と最も近い関係は？",
        "options": ["教師：学校", "本：読書", "車：道路", "食事：料理"],
        "answer": 0
    },
    {
        "category": "言語理解",
        "q": "「原因」に対する「結果」と同じ関係は？",
        "options": ["質問：回答", "朝：夜", "山：川", "赤：青"],
        "answer": 0
    },
    {
        "category": "言語理解",
        "q": "「客観的」の意味として最も近いものは？",
        "options": ["自分の感情を中心に考える", "事実や第三者の視点を重視する", "直感だけで判断する", "感情を表現する"],
        "answer": 1
    },
    {
        "category": "言語理解",
        "q": "「温故知新」の意味として最も近いものは？",
        "options": ["古いものを捨てる", "過去から学び新しい知識を得る", "新しいものだけを重視する", "昔の方法を変えない"],
        "answer": 1
    },
    {
        "category": "数的推論",
        "q": "80の25%はいくつ？",
        "options": ["10", "15", "20", "25"],
        "answer": 2
    },
    {
        "category": "数的推論",
        "q": "1, 4, 9, 16, 25、次に来る数字は？",
        "options": ["30", "32", "36", "49"],
        "answer": 2
    },
    {
        "category": "数的推論",
        "q": "1,200円の商品が20%引きになった。価格はいくら？",
        "options": ["840円", "900円", "960円", "1,000円"],
        "answer": 2
    },
    {
        "category": "数的推論",
        "q": "時速60kmで2時間30分走ると何km進む？",
        "options": ["120km", "135km", "150km", "180km"],
        "answer": 2
    },
    {
        "category": "数的推論",
        "q": "5人で同じ金額を出し、合計3,500円になった。1人あたりはいくら？",
        "options": ["500円", "600円", "700円", "750円"],
        "answer": 2
    },
    {
        "category": "規則性・推論",
        "q": "○、△、○、△、○、次に来る図形は？",
        "options": ["○", "△", "□", "◇"],
        "answer": 1
    },
    {
        "category": "規則性・推論",
        "q": "月曜日、火曜日、水曜日、次の曜日は？",
        "options": ["金曜日", "木曜日", "土曜日", "日曜日"],
        "answer": 1
    },
    {
        "category": "規則性・推論",
        "q": "2、5、10、17、26、次に来る数字は？",
        "options": ["35", "36", "37", "38"],
        "answer": 2
    },
    {
        "category": "規則性・推論",
        "q": "赤、青、緑、赤、青、次に来る色は？",
        "options": ["赤", "青", "緑", "黄"],
        "answer": 2
    },
    {
        "category": "規則性・推論",
        "q": "1、1、2、3、5、8、次に来る数字は？",
        "options": ["10", "11", "12", "13"],
        "answer": 3
    }
]

# ==========================================
# 問題データ：自己評価 30問
# ==========================================
self_questions = {
    "注意・集中管理": [
        "一つの作業に一定時間集中し続けることができる。",
        "作業中に気が散っても、元の作業に戻ることができる。",
        "重要なことに注意を向け続けることができる。",
        "人の話を最後まで集中して聞くことができる。",
        "細かなミスや見落としに自分で気づくことができる。",
        "複数の情報があっても、必要なものに注意を向けられる。",
        "作業の途中で別のことに気を取られにくい。",
        "時間を意識しながら作業を進められる。",
        "興味が薄い作業でも必要な集中力を保てる。",
        "作業の優先順位を意識して取り組める。"
    ],
    "計画・実行能力": [
        "やるべきことを整理して計画を立てられる。",
        "計画したことを最後まで実行できる。",
        "締め切りから逆算して行動できる。",
        "面倒なことでも必要なら取り組み始められる。",
        "予定外のことが起きても柔軟に対応できる。",
        "長期的な目標に向けて努力を続けられる。",
        "複数の作業を適切な順番で進められる。",
        "必要なときに自分の行動を修正できる。",
        "感情に左右されず冷静に判断できる。",
        "一度始めたことを途中で投げ出さずに進められる。"
    ],
    "対人・コミュニケーション": [
        "相手の気持ちや立場を想像できる。",
        "相手の話の意図を理解することが得意だ。",
        "場面に応じて適切な言葉を選べる。",
        "自分の考えを相手に分かりやすく伝えられる。",
        "相手の表情や声の変化に気づきやすい。",
        "複数人で協力して物事を進めることができる。",
        "意見が違う人とも冷静に話し合える。",
        "初対面の人とも必要なコミュニケーションが取れる。",
        "相手の言葉を文字どおりだけでなく文脈から理解できる。",
        "人間関係で問題が起きたときに解決策を考えられる。"
    ]
}

# ==========================================
# セッション状態
# ==========================================
if "page" not in st.session_state:
    st.session_state.page = "home"

if "results" not in st.session_state:
    st.session_state.results = None

# ==========================================
# 共通ヘッダー
# ==========================================
st.sidebar.title("🧠 あなたの脳力診断")
st.sidebar.caption("YOUR BRAIN PROFILE")
st.sidebar.divider()

page = st.sidebar.radio(
    "メニュー",
    ["トップページ", "無料診断", "診断結果"],
    index=["home", "test", "result"].index(st.session_state.page)
)

page_map = {
    "トップページ": "home",
    "無料診断": "test",
    "診断結果": "result"
}

st.session_state.page = page_map[page]

# ==========================================
# トップページ
# ==========================================
if st.session_state.page == "home":

    st.markdown(
        '<div class="main-title">あなたの脳力診断</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sub-title">YOUR BRAIN PROFILE</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.image(
        "https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=1400",
        use_container_width=True
    )

    st.markdown("## 自分の能力を知る。自分の特性を知る。")

    st.write(
        "あなたの思考力、認知能力、行動特性、"
        "コミュニケーション能力を多角的に分析します。"
    )

    st.write(
        "得意なことだけでなく、苦手なことや能力のバランスも可視化。"
        "自分に合った働き方や環境を考えるためのヒントを提供します。"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("診断問題数", "50問")

    with col2:
        st.metric("分析領域", "7領域")

    with col3:
        st.metric("利用料金", "無料")

    st.info(
        "このサービスは自己理解を目的とした独自の参考診断です。"
        "医学的診断や正式なIQ検査ではありません。"
    )

    if st.button("無料診断を始める", type="primary", use_container_width=True):
        st.session_state.page = "test"
        st.rerun()

# ==========================================
# 診断ページ
# ==========================================
elif st.session_state.page == "test":

    st.markdown("# 🧠 無料脳力診断")
    st.write("全50問です。自分に最も近い回答を選択してください。")

    st.progress(0.0, text="診断を開始してください")

    with st.form("diagnosis_form"):

        st.markdown("## PART 1：認知能力テスト")
        st.caption("正解のある問題です。落ち着いて回答してください。")

        cognitive_answers = {}

        for i, q in enumerate(cognitive_questions):
            st.markdown(f"**Q{i+1}. {q['q']}**")

            cognitive_answers[i] = st.radio(
                "回答を選択",
                q["options"],
                index=None,
                key=f"cognitive_{i}",
                label_visibility="collapsed"
            )

            st.divider()

        st.markdown("## PART 2：注意・集中管理")
        st.caption("普段の自分に最も近い回答を選んでください。")

        self_answers = {}
        question_number = 21

        scale = [
            "まったく当てはまらない",
            "あまり当てはまらない",
            "どちらともいえない",
            "やや当てはまる",
            "非常によく当てはまる"
        ]

        for category, questions in self_questions.items():

            st.markdown(f"### {category}")

            for j, question in enumerate(questions):

                st.markdown(f"**Q{question_number}. {question}**")

                self_answers[f"{category}_{j}"] = st.radio(
                    "回答を選択",
                    scale,
                    index=None,
                    key=f"self_{category}_{j}",
                    label_visibility="collapsed"
                )

                question_number += 1

            st.divider()

        submitted = st.form_submit_button(
            "診断結果を見る",
            type="primary",
            use_container_width=True
        )

    if submitted:

        missing_cognitive = [
            i for i, answer in cognitive_answers.items()
            if answer is None
        ]

        missing_self = [
            key for key, answer in self_answers.items()
            if answer is None
        ]

        if missing_cognitive or missing_self:
            st.error(
                f"未回答の問題があります。"
                f"残り {len(missing_cognitive) + len(missing_self)} 問です。"
            )

        else:

            # 認知能力の採点
            cognitive_scores = {}

            for category in [
                "論理的思考",
                "言語理解",
                "数的推論",
                "規則性・推論"
            ]:

                questions = [
                    (i, q) for i, q in enumerate(cognitive_questions)
                    if q["category"] == category
                ]

                correct = sum(
                    cognitive_answers[i] == q["options"][q["answer"]]
                    for i, q in questions
                )

                cognitive_scores[category] = round(
                    correct / len(questions) * 100
                )

            # 自己評価の採点
            self_scores = {}

            for category, questions in self_questions.items():

                values = []

                for j in range(len(questions)):
                    key = f"{category}_{j}"
                    answer = self_answers[key]
                    values.append(scale.index(answer) + 1)

                self_scores[category] = round(
                    (sum(values) / len(values) - 1) / 4 * 100
                )

            results = {
                **cognitive_scores,
                **self_scores
            }

            st.session_state.results = results
            st.session_state.page = "result"
            st.rerun()

# ==========================================
# 結果ページ
# ==========================================
elif st.session_state.page == "result":

    st.markdown("# 📊 あなたの脳力診断結果")

    if st.session_state.results is None:

        st.warning("まだ診断結果がありません。先に診断を受けてください。")

        if st.button("診断を始める"):
            st.session_state.page = "test"
            st.rerun()

    else:

        results = st.session_state.results

        st.success("診断が完了しました！")

        st.markdown("## あなたの能力プロフィール")

        average_score = round(
            sum(results.values()) / len(results)
        )

        st.metric("7領域の参考平均スコア", f"{average_score} / 100")

        st.caption(
            "独自テストによる参考値です。IQ、偏差値、"
            "医学的な診断結果を意味するものではありません。"
        )

        # レーダーチャート
        categories = list(results.keys())
        values = list(results.values())

        fig = go.Figure()

        fig.add_trace(
            go.Scatterpolar(
                r=values + [values[0]],
                theta=categories + [categories[0]],
                fill="toself",
                name="あなたのスコア"
            )
        )

        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            showlegend=False,
            height=550,
            margin=dict(t=40, b=40, l=50, r=50)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("## 領域別の分析")

        for category, score in results.items():

            st.markdown(f"**{category}：{score} / 100**")
            st.progress(score / 100)

            if score >= 80:
                st.write("この独自テストでは比較的高いスコアでした。")
            elif score >= 60:
                st.write("この独自テストでは中程度のスコアでした。")
            else:
                st.write("この独自テストでは、今後詳しく確認したい領域です。")

        st.divider()

        st.markdown("## 次のステップ")

        st.write(
            "今回の結果は自己理解のための参考情報です。"
            "能力の優劣や医学的な状態を確定するものではありません。"
        )

        st.info(
            "今後は認知能力の問題数や難易度を増やし、"
            "検査の信頼性・妥当性を検証したうえで、"
            "より詳しい分析機能を追加していきます。"
        )

        if st.button("もう一度診断する", use_container_width=True):
            st.session_state.results = None
            st.session_state.page = "test"
            st.rerun()
