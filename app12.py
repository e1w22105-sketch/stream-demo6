import streamlit as st
import random
import time

# ============================================
#  ページ状態の初期化
# ============================================
if "page" not in st.session_state:
    st.session_state.page = "input"

if "result_sentence" not in st.session_state:
    st.session_state.result_sentence = ""

# ============================================
#  ▼▼ 入力ページ ▼▼
# ============================================
if st.session_state.page == "input":

    st.title("モヤモヤねじまげマシーン")

    st.write("「なにが」「いつ」「どこ」「なにをする」を入力して世界を少しズラします")

    # --- 入力欄 ---
    col1, col2, col3, col4 = st.columns([2,2,2,2])

    with col1:
        who = st.text_input("なにが", key="input_who")

    with col2:
        when = st.text_input("いつ", key="input_when")

    with col3:
        where = st.text_input("どこ", key="input_where")

    with col4:
        what = st.text_input("なにをする", key="input_what")

    # 助詞
    particle = st.radio("助詞", ["で", "に"], horizontal=True, key="particle")

    # 固定
    fixed = st.multiselect(
        "固定する部分（「なにが」は常に固定）",
        ["いつ", "どこ", "なにをする"],
        key="fixed"
    )

    # --- 変換語録 ---
    when_list = ["昨日", "3秒前", "永遠の過去", "給食の時間", "月が綺麗な夜", "夏のボーナス支給日",
        "テスト前夜", "夢の中で", "朝礼の途中で", "地球が止まった瞬間に", "みんなが寝静まったあと",
        "AIが反乱した日", "運命が狂ったとき", "電車が止まった瞬間", "バグった時間軸で",
        "夕立が降る頃", "誰もいない放課後", "SNSがバズった日", "冷蔵庫が喋った日",
        "Wi-Fiが消えた夜", "夏休み最終日", "スマホを忘れた朝", "神様が暇だった午後",
        "アラームが鳴らなかった朝", "空気がやけに甘い夜", "寝坊した日",
        "傘を持たなかった雨の日", "コンビニが光り輝いた夜", "全部がうまくいく前兆の日"]
    
    where_list = ["遊園地", "会議室", "宇宙船", "コンビニの前", "風呂場", "心の中", "夢の跡地",
        "メタバース", "誰かの家", "砂漠の真ん中", "校長室", "Wi-Fiが弱い部屋", "自販機の裏",
        "海辺", "トイレの個室", "図書館のすみっこ", "屋上", "エレベーターの中",
        "カフェテラス", "オンライン会議中", "おばあちゃん家", "修学旅行のバスの中",
        "深夜のファミレス", "地下通路", "公園のベンチ", "山頂", "教室の隅", "宇宙の端っこ",
        "スマホの中", "閉店間際のスーパー", "思い出の中"]
    
    what_list = ["踊り狂う", "突然叫ぶ", "カレーをこぼす", "睡魔に打ち勝つ", "逃げ出す", "告白する",
        "悟りを開く", "Wi-Fiを直す", "パワポを落とす", "AIと語り合う", "上司を召喚する",
        "エラーを起こす", "くしゃみを我慢する", "世界を救う", "唐突に笑い出す",
        "空を見上げて泣く", "人生をリセットする", "バナナの皮で滑る", "知らない人に挨拶する",
        "ポエムを詠む", "スライドを間違える", "電源を落とす", "舌をやけどする",
        "サーバーを落とす", "現実逃避する", "寝落ちする", "友情を確かめ合う",
        "エアギターをする", "猫になる", "踊り出す", "呟いて消える", "転生する",
        "レポートを提出し忘れる", "青春をやり直す", "推しに遭遇する", "ドーナツを嗅ぐ",
        "AIに恋をする", "記憶を失う", "鏡に話しかける", "スイッチを押し間違える",
        "新しい世界を創る", "笑いすぎて泣く", "冷蔵庫を抱きしめる", "夢を食べる",
        "心を閉ざす", "やる気を充電する", "影と握手する", "空気を読む", "想像を現実に変える",
        "コードを書き換える", "愛を叫ぶ", "エモくなる", "雲の上を歩く", "自分の名前を忘れる",
        "運命を信じる", "すべてを諦める", "データを削除する", "再起動する",
        "花びらを数える", "ヒントを探す", "世界線をずらす", "未来を予告する",
        "ガチャを引く", "通知を無視する", "いいねを押す", "真実を語る"]

    # --- ボタン ---
    if st.button("変換！"):

        if not who:
            st.warning("「なにが」は必須です！")
        else:
            new_when = when if "いつ" in fixed or not when else random.choice(when_list)
            new_where = where if "どこ" in fixed or not where else random.choice(where_list)
            new_what = what if "なにをする" in fixed or not what else random.choice(what_list)

            where_phrase = f"{new_where}{particle}" if new_where else ""

            parts = [new_when, f"{who}が", where_phrase, new_what]
            parts = [p for p in parts if p]

            st.session_state.result_sentence = "、".join(parts)

            st.session_state.page = "result"
            st.rerun()


# ============================================
#  ▼▼ 結果ページ ▼▼
# ============================================
elif st.session_state.page == "result":

    # --- アニメーションCSS（段階表示 & ジャジャーン） ---
    st.markdown("""
    <style>
        .loading-dot {
            animation: blink 1.2s infinite;
        }
        @keyframes blink {
            0% {opacity: 0;}
            50% {opacity: 1;}
            100% {opacity: 0;}
        }

        .pop-step {
            opacity: 0;
            animation: popStep 0.4s forwards;
        }
        @keyframes popStep {
            0%   { opacity:0; transform: scale(0.6); }
            60%  { opacity:1; transform: scale(1.2); }
            100% { opacity:1; transform: scale(1.0); }
        }

        .final-pop {
            opacity: 0;
            animation: finalPop 0.6s forwards ease-out;
        }
        @keyframes finalPop {
            0%   { opacity:0; transform: scale(0.5); }
            70%  { opacity:1; transform: scale(1.3); }
            100% { opacity:1; transform: scale(1.0); }
        }
    </style>
    """, unsafe_allow_html=True)

    # --- 読み込みアニメーション ---
    placeholder = st.empty()
    with placeholder.container():
        st.markdown("### 世界線をゆがめ中… <span class='loading-dot'>.</span><span class='loading-dot'>.</span><span class='loading-dot'>.</span>", unsafe_allow_html=True)
        time.sleep(1.6)

    placeholder.empty()
    time.sleep(0.3)

    # --- できたタイトル ---
    st.markdown("<h3 style='animation: popStep 0.4s;'>💥世界がちょっとズレました！</h3>", unsafe_allow_html=True)
    time.sleep(0.5)

    # ============================================
    #  ▼▼ パーツを順番にポンッと表示 ▼▼
    # ============================================
    parts = st.session_state.result_sentence.split("、")
    labels = ["いつ", "なにが", "どこで", "なにをした"]

    for i, (label, part) in enumerate(zip(labels, parts)):
        st.markdown(
            f"<p class='pop-step' style='font-size:1.3rem; font-weight:600; animation-delay:{i*0.4}s;'>"
            f"{label} → <b>{part}</b>"
            f"</p>",
            unsafe_allow_html=True
        )
        time.sleep(0.4)

    # ============================================
    #  ▼▼ ジャジャーン！ ▼▼
    # ============================================
    time.sleep(1.3)
    st.markdown(
        f"<p class='final-pop' style='font-size:1.7rem; font-weight:800; margin-top:25px;'>"
        f"{st.session_state.result_sentence}"
        f"</p>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    # --- 戻る ---
    if st.button("もう一度"):
        st.session_state.page = "input"
        st.rerun()

    # --- アンケートリンク ---
    st.markdown("---")
    st.markdown("### ご意見・ご感想はこちら！")
    
    google_form_url = "https://docs.google.com/forms/d/e/1FAIpQLSeD3cGhZgaf22ZcINlOFFefav5nJAtCzWvkIQbI44vMJXj52A/viewform?usp=preview"  # ←ここをあなたのURLに変更！
    
    if st.button("アンケートに回答する"):
        st.markdown(f"[Googleフォームを開く]({google_form_url})", unsafe_allow_html=True)
