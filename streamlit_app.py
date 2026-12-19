import base64
import html
from datetime import datetime

import streamlit as st
import streamlit.components.v1 as components


BUDGET = 20_000
CASH_TO_PAY = 20_000
ITEMS = [
    {"id": "apple", "name": "사과", "price": 700, "bundle_size": 6, "emoji": "🍎", "color": "#ffe0dc"},
    {"id": "banana", "name": "바나나", "price": 500, "bundle_size": 8, "emoji": "🍌", "color": "#fff2bd"},
    {"id": "bread", "name": "빵", "price": 1_200, "bundle_size": 3, "emoji": "🥐", "color": "#ffe5bf"},
    {"id": "milk", "name": "우유", "price": 900, "bundle_size": 4, "emoji": "🥛", "color": "#e4f2ff"},
    {"id": "juice", "name": "주스", "price": 800, "bundle_size": 5, "emoji": "🧃", "color": "#ffebc2"},
    {"id": "pencil", "name": "연필", "price": 500, "bundle_size": 8, "emoji": "✏️", "color": "#fff1bd"},
    {"id": "notebook", "name": "공책", "price": 1_000, "bundle_size": 4, "emoji": "📒", "color": "#e1f3df"},
    {"id": "crayons", "name": "색연필", "price": 1_500, "bundle_size": 3, "emoji": "🖍️", "color": "#f8e2ff"},
    {"id": "rope", "name": "줄넘기", "price": 2_500, "bundle_size": 2, "emoji": "🪢", "color": "#e3e7ff"},
    {"id": "ball", "name": "공", "price": 3_000, "bundle_size": 2, "emoji": "⚽", "color": "#e4f4ff"},
    {"id": "stickers", "name": "스티커", "price": 300, "bundle_size": 10, "emoji": "⭐", "color": "#fff1d6"},
    {"id": "cards", "name": "카드 게임", "price": 2_000, "bundle_size": 2, "emoji": "🃏", "color": "#ffe4ec"},
    {"id": "cap", "name": "야구 모자", "price": 2_500, "bundle_size": 2, "emoji": "🧢", "color": "#e1efff"},
    {"id": "flower", "name": "꽃씨", "price": 600, "bundle_size": 6, "emoji": "🌷", "color": "#fce4f2"},
    {"id": "console", "name": "휴대용 게임기", "price": 8_000, "bundle_size": 2, "emoji": "🎮", "color": "#e5e3ff"},
    {"id": "game_cartridge", "name": "게임 칩", "price": 4_000, "bundle_size": 2, "emoji": "🕹️", "color": "#e4f4ff"},
    {"id": "headphones", "name": "유선 헤드폰", "price": 5_000, "bundle_size": 2, "emoji": "🎧", "color": "#ffe4ec"},
    {"id": "robot", "name": "로봇 장난감", "price": 6_000, "bundle_size": 2, "emoji": "🤖", "color": "#e1f3df"},
]
ITEMS_BY_ID = {item["id"]: item for item in ITEMS}
ITEMS_BY_NAME = {item["name"]: item for item in ITEMS}

st.set_page_config(page_title="나만의 돈 관리 시장 게임", page_icon="🛍️", layout="wide")
market_shelf_image = base64.b64encode(
    b"""<svg xmlns="http://www.w3.org/2000/svg" width="720" height="540" viewBox="0 0 720 540">
    <rect width="720" height="540" fill="#f3d9aa"/>
    <rect x="28" y="35" width="664" height="30" rx="8" fill="#bd7740"/>
    <rect x="28" y="70" width="664" height="15" rx="5" fill="#8e562f"/>
    <rect x="28" y="218" width="664" height="30" rx="8" fill="#bd7740"/>
    <rect x="28" y="253" width="664" height="15" rx="5" fill="#8e562f"/>
    <rect x="28" y="401" width="664" height="30" rx="8" fill="#bd7740"/>
    <rect x="28" y="436" width="664" height="15" rx="5" fill="#8e562f"/>
    <g opacity=".82">
      <rect x="62" y="112" width="74" height="90" rx="10" fill="#e76d57"/>
      <rect x="151" y="130" width="70" height="72" rx="10" fill="#f5c34e"/>
      <rect x="236" y="103" width="76" height="99" rx="10" fill="#8fbd83"/>
      <rect x="327" y="125" width="78" height="77" rx="10" fill="#7fb9ce"/>
      <rect x="424" y="108" width="74" height="94" rx="10" fill="#d998ba"/>
      <rect x="515" y="128" width="65" height="74" rx="10" fill="#ef9b4b"/>
      <rect x="596" y="104" width="61" height="98" rx="10" fill="#91a9d8"/>
      <circle cx="98" cy="146" r="20" fill="#fff1d2"/>
      <circle cx="185" cy="158" r="18" fill="#fff1d2"/>
      <circle cx="274" cy="142" r="22" fill="#fff1d2"/>
      <circle cx="366" cy="153" r="18" fill="#fff1d2"/>
      <circle cx="461" cy="143" r="21" fill="#fff1d2"/>
      <circle cx="548" cy="158" r="18" fill="#fff1d2"/>
      <circle cx="626" cy="142" r="22" fill="#fff1d2"/>
      <rect x="83" y="298" width="82" height="88" rx="10" fill="#f2bc48"/>
      <rect x="180" y="281" width="69" height="105" rx="10" fill="#e78568"/>
      <rect x="265" y="300" width="81" height="86" rx="10" fill="#8fbd83"/>
      <rect x="362" y="278" width="77" height="108" rx="10" fill="#8ba9d5"/>
      <rect x="454" y="298" width="72" height="88" rx="10" fill="#d998ba"/>
      <rect x="541" y="282" width="88" height="104" rx="10" fill="#ed9850"/>
      <path d="M95 324h58M192 309h45M278 326h54M376 306h50M466 324h47M554 310h62"
        stroke="#fff4dd" stroke-width="8" stroke-linecap="round"/>
    </g>
    </svg>"""
).decode("ascii")
st.markdown(
    """
    <style>
      .stApp {
        background-image:
          linear-gradient(rgba(255, 249, 232, .78), rgba(255, 241, 223, .78)),
          url("data:image/svg+xml;base64,MARKET_SHELF_IMAGE");
        background-size: cover, 720px 540px;
        background-position: center, center top;
        background-attachment: fixed;
      }
      .main .block-container { max-width: 1400px; padding-top: 2rem; }
      .market-banner {
        padding: 1.15rem 1.4rem; margin-bottom: 1rem; border-radius: 20px;
        color: #5a3518; background: linear-gradient(100deg, #ffd36e, #ffae75);
        border: 2px solid #f59b4a; box-shadow: 0 5px 14px #b26a3020;
      }
      div[data-testid="stToast"] {
        position: fixed !important; top: 50% !important; left: 50% !important;
        right: auto !important; transform: translate(-50%, -50%) !important;
        width: min(520px, calc(100vw - 32px)); z-index: 999999 !important;
        padding: 1rem !important; border: 3px solid #a31616 !important;
        border-radius: 18px !important; background: #fff0ef !important;
        box-shadow: 0 12px 40px #4c17175c !important; text-align: center;
        font-size: 1.25rem !important; font-weight: 800 !important;
      }
      .product-options {
        display: grid; grid-template-columns: 1fr 1fr; gap: 5px;
        margin: .1rem 0 .45rem;
      }
      .product-option {
        position: relative; display: grid; place-items: center; gap: 2px;
        min-height: 84px; border-radius: 12px;
      }
      .product-option.single {
        border: 1px solid #fff; box-shadow: inset 0 0 0 1px #70421b18;
      }
      .product-option.bundle {
        border: 2px solid #b77c33;
        background: repeating-linear-gradient(135deg, #f3d28b 0 9px, #e8bd68 9px 18px);
        box-shadow: inset 0 0 0 1px #fff8;
      }
      .product-option.bundle::before {
        position: absolute; inset: 0 40%; content: "";
        border-right: 1px solid #b77c33; border-left: 1px solid #b77c33;
        background: #fff3;
      }
      .product-emoji { z-index: 1; font-size: 1.8rem; line-height: 1; }
      .bundle-items {
        z-index: 1; display: grid; justify-items: center; align-items: center;
        width: 82%; font-size: .95rem; line-height: 1;
      }
      .product-option-label {
        z-index: 1; padding: 1px 5px; border-radius: 7px;
        background: #fffdf0e8; color: #573616; font-size: .65rem;
        font-weight: 750; line-height: 1.25;
      }
      .product-price {
        display: grid; grid-template-columns: 1fr 1fr; gap: 4px;
        margin: .25rem 0 .45rem; padding: 5px;
        border: 1px solid #8a5a21; border-radius: 9px;
        background: #fff; color: #26170c;
      }
      .product-price div {
        display: flex; flex-direction: column; align-items: center;
        gap: 2px; padding: 4px; border-radius: 6px; background: #fff4d8;
      }
      .product-price span { color: #603e20; font-size: .72rem; font-weight: 700; }
      .product-price strong { color: #26170c; font-size: .95rem; font-weight: 850; }
      .cart-unit-price {
        display: flex; justify-content: space-between; align-items: center;
        margin: .25rem 0 .45rem; padding: 8px 10px;
        border: 1px solid #8a5a21; border-radius: 9px; background: #fff;
      }
      .cart-unit-price span { color: #603e20; font-size: .8rem; font-weight: 700; }
      .cart-unit-price strong { color: #26170c; font-size: 1rem; font-weight: 850; }
      .savings-card {
        display: flex; align-items: center; gap: 16px; max-width: 620px;
        margin: 1rem 0; padding: 14px 18px; border: 2px solid #72a879;
        border-radius: 18px; background: #f0fff1; color: #244b2c;
      }
      .savings-wallet { position: relative; flex: 0 0 124px; height: 90px; }
      .wallet-body {
        position: absolute; left: 5px; bottom: 4px; width: 106px; height: 64px;
        border: 3px solid #87561f; border-radius: 14px;
        background: #e6ad52; box-shadow: inset 0 5px 0 #f3cb7c;
      }
      .saving-bill {
        position: absolute; z-index: 2; top: 0; left: 25px; display: grid;
        place-items: center; width: 72px; height: 32px; box-sizing: border-box;
        border: 2px solid #37894d; border-radius: 5px; background: #a9e3ad;
        color: #205b32; font-size: .85rem; font-weight: 850;
        animation: deposit-money 1.6s cubic-bezier(.2, .75, .3, 1) forwards;
      }
      .wallet-front {
        position: absolute; z-index: 3; left: 5px; bottom: 4px;
        width: 106px; height: 32px; box-sizing: border-box;
        border: 3px solid #87561f; border-top-width: 4px;
        border-radius: 5px 5px 12px 12px; background: #d7953d;
      }
      .wallet-clasp {
        position: absolute; z-index: 4; left: 49px; bottom: 14px;
        width: 20px; height: 12px; border: 2px solid #87561f;
        border-radius: 5px; background: #f5d477;
      }
      .savings-card h3 { margin: 0 0 5px; color: #244b2c; }
      .savings-card p { margin: 0; color: #244b2c; }
      @keyframes deposit-money {
        0% { transform: translateY(-4px) rotate(-5deg); opacity: 1; }
        75% { transform: translateY(52px) rotate(0); opacity: 1; }
        100% { transform: translateY(58px); opacity: 0; }
      }
      @media (prefers-reduced-motion: reduce) {
        .saving-bill { animation: none; top: 22px; opacity: 1; }
      }
      div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #fffdf8;
        border-color: #f3d9b8;
      }
      div.stButton > button {
        border-radius: 12px; border: 1px solid #edbd79; color: #573616;
        background: #fff2d6; font-weight: 650;
      }
      div.stButton > button:hover { border-color: #e88c38; color: #713e16; }
    </style>
    """.replace("MARKET_SHELF_IMAGE", market_shelf_image),
    unsafe_allow_html=True,
)

if "game_phase" not in st.session_state:
    st.session_state.game_phase = "intro"
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
    st.session_state.game_phase = "intro"
if "cart" not in st.session_state:
    st.session_state.cart = {
        item["id"]: {"single": 0, "bundle": 0} for item in ITEMS
    }
if "opportunity_cost_choice" not in st.session_state:
    st.session_state.opportunity_cost_choice = "선택해 주세요"


def won(amount):
    return f"{amount:,}원"


def render_market_music():
    components.html(
        """
        <div class="music-player">
          <strong>🎵 신나는 시장 음악</strong>
          <button id="play" type="button">▶ 음악 켜기</button>
          <button id="stop" type="button" disabled>■ 음악 끄기</button>
          <span id="status" role="status">원할 때 음악을 켜 보세요.</span>
        </div>
        <style>
          body { margin: 0; font-family: sans-serif; color: #573616; }
          .music-player {
            display: flex; align-items: center; flex-wrap: wrap; gap: 8px;
            padding: 10px 12px; border: 1px solid #edbd79; border-radius: 12px;
            background: #fff8e9; font-size: 14px;
          }
          button {
            padding: 7px 10px; border: 1px solid #edbd79; border-radius: 9px;
            background: #fff2d6; color: #573616; font-weight: 650;
            cursor: pointer;
          }
          button:disabled { cursor: default; opacity: .55; }
          #status { color: #765735; }
        </style>
        <script>
          const playButton = document.getElementById("play");
          const stopButton = document.getElementById("stop");
          const status = document.getElementById("status");
          const melody = [
            523.25, 659.25, 783.99, 659.25, 587.33, 659.25, 783.99, 880,
            783.99, 659.25, 523.25, 587.33, 659.25, 783.99, 659.25, 523.25
          ];
          const bass = [130.81, 164.81, 196, 164.81];
          let audio = null;
          let timer = null;
          let step = 0;

          function playNote(frequency, start, duration, volume) {
            const oscillator = audio.createOscillator();
            const gain = audio.createGain();
            oscillator.type = "triangle";
            oscillator.frequency.setValueAtTime(frequency, start);
            gain.gain.setValueAtTime(0.0001, start);
            gain.gain.exponentialRampToValueAtTime(volume, start + 0.02);
            gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
            oscillator.connect(gain);
            gain.connect(audio.destination);
            oscillator.start(start);
            oscillator.stop(start + duration);
          }

          function playStep() {
            const start = audio.currentTime + 0.02;
            playNote(melody[step], start, 0.2, 0.12);
            if (step % 2 === 0) {
              playNote(bass[(step / 2) % bass.length], start, 0.35, 0.07);
            }
            step = (step + 1) % melody.length;
            timer = window.setTimeout(playStep, 250);
          }

          playButton.addEventListener("click", async () => {
            if (audio) return;
            const AudioContext = window.AudioContext || window.webkitAudioContext;
            if (!AudioContext) {
              status.textContent = "이 브라우저에서는 음악을 재생할 수 없어요.";
              return;
            }
            audio = new AudioContext();
            try {
              await audio.resume();
            } catch {
              await audio.close();
              audio = null;
              status.textContent = "음악을 시작할 수 없어요. 브라우저 설정을 확인해 주세요.";
              return;
            }
            step = 0;
            playStep();
            playButton.disabled = true;
            stopButton.disabled = false;
            status.textContent = "시장 음악이 재생 중이에요!";
          });

          stopButton.addEventListener("click", () => {
            window.clearTimeout(timer);
            if (audio) audio.close();
            audio = null;
            playButton.disabled = false;
            stopButton.disabled = true;
            status.textContent = "음악을 멈췄어요.";
          });
        </script>
        """,
        height=108,
    )


def item_units(item, counts):
    return counts["single"] + counts["bundle"] * item["bundle_size"]


def cart_total(cart):
    return sum(
        item["price"] * item_units(item, cart[item["id"]])
        for item in ITEMS
    )


def add_to_cart(item_id, kind):
    updated_cart = {
        key: counts.copy() for key, counts in st.session_state.cart.items()
    }
    updated_cart[item_id][kind] += 1
    st.session_state.cart = updated_cart


def remove_from_cart(item_id, kind):
    updated_cart = {
        key: counts.copy() for key, counts in st.session_state.cart.items()
    }
    updated_cart[item_id][kind] = max(0, updated_cart[item_id][kind] - 1)
    st.session_state.cart = updated_cart


def make_receipt(cart, total, opportunity_cost, student_name):
    lines = [
        f"{student_name}의 시장 게임 영수증",
        f"이름: {student_name}",
        f"구매 시각: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "-" * 30,
    ]
    for item in ITEMS:
        counts = cart[item["id"]]
        units = item_units(item, counts)
        if units:
            choices = []
            if counts["single"]:
                choices.append(f"낱개 {counts['single']}개")
            if counts["bundle"]:
                choices.append(
                    f"묶음 {counts['bundle']}개 "
                    f"({item['bundle_size']}개씩)"
                )
            lines.append(
                f"{item['name']} {', '.join(choices)} = {units}개, "
                f"{won(item['price'] * units)}"
            )
    lines.extend(
        [
            "-" * 30,
            f"구매한 물건 합계: {won(total)}",
            f"처음 예산: {won(BUDGET)}",
            f"저축한 돈: {won(BUDGET - total)}",
            f"낸 돈: {won(CASH_TO_PAY)}",
            f"거스름돈: {won(CASH_TO_PAY - total)}",
        ]
    )
    if opportunity_cost:
        item = ITEMS_BY_NAME[opportunity_cost]
        lines.append(
            f"이번에 포기한 대안: {opportunity_cost} ({won(item['price'])} / 개)"
        )
    lines.append("-" * 30)
    return "\n".join(lines)


def make_receipt_illustration(receipt):
    lines = receipt.splitlines()
    heading = html.escape(lines[0])
    receipt_rows = []
    for line in lines[1:]:
        if line.startswith("-"):
            receipt_rows.append('<div class="receipt-perforation"></div>')
        elif line.startswith(("구매한 물건 합계:", "저축한 돈:", "거스름돈:")):
            receipt_rows.append(
                f'<p class="receipt-total">{html.escape(line)}</p>'
            )
        else:
            receipt_rows.append(f"<p>{html.escape(line)}</p>")

    return f"""
    <style>
      .receipt-paper {{
        max-width: 620px; margin: 12px auto 22px; padding: 28px 34px;
        color: #382d24; background: #fffefa; border: 1px solid #e8dfd1;
        box-shadow: 0 8px 24px #59452c24;
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      }}
      .receipt-paper h3 {{
        margin: 0 0 20px; color: #493725; text-align: center;
        font-family: sans-serif; font-size: 1.25rem;
      }}
      .receipt-paper p {{ margin: 9px 0; font-size: .95rem; }}
      .receipt-perforation {{
        margin: 17px 0; border-top: 2px dashed #d8cbb8;
      }}
      .receipt-paper .receipt-total {{
        padding: 8px 10px; border-radius: 8px; background: #fff1d2;
        font-weight: 800;
      }}
      .learning-card {{
        max-width: 620px; margin: 18px auto; padding: 22px 24px;
        border: 2px solid #f0bf56; border-radius: 18px;
        background: linear-gradient(135deg, #fff4cf, #ffe7b0);
        color: #513916; text-align: center;
      }}
      .learning-card .learning-title {{
        margin-bottom: 8px; font-size: 1rem; font-weight: 700;
      }}
      .learning-card .learning-message {{
        font-size: 1.35rem; font-weight: 850; line-height: 1.5;
      }}
      @media (max-width: 600px) {{
        .receipt-paper {{ padding: 20px 16px; }}
        .receipt-paper p {{ font-size: .82rem; }}
        .learning-card .learning-message {{ font-size: 1.12rem; }}
      }}
    </style>
    <div class="receipt-paper">
      <h3>🛍️ {heading}</h3>
      {''.join(receipt_rows)}
    </div>
    <div class="learning-card">
      <div class="learning-title">🌟 오늘의 배움</div>
      <div class="learning-message">필요한 것과 원하는 것을 생각해 돈을 써요!</div>
    </div>
    """


def make_printable_receipt(receipt):
    receipt_illustration = make_receipt_illustration(receipt)
    return f"""<!doctype html>
<html lang="ko">
<meta charset="utf-8">
<title>시장 게임 영수증</title>
<style>
  body {{ max-width: 720px; margin: 40px auto; padding: 24px; font-family: sans-serif; }}
  @media print {{ body {{ margin: 0 auto; }} }}
</style>
{receipt_illustration}
</html>"""


@st.dialog("🧾 구매 영수증", width="large")
def show_receipt_dialog(receipt):
    st.caption("이번 시장 게임에서 산 물건과 계산 결과예요.")
    st.markdown(make_receipt_illustration(receipt), unsafe_allow_html=True)
    with st.expander("영수증 글자를 복사하고 싶어요"):
        st.text_area(
            "복사할 영수증 내용",
            value=receipt,
            height=280,
            key="receipt_dialog_text",
        )
    st.info("완성한 영수증을 선생님께 공유해 주세요.")
    st.download_button(
        "영수증 HTML 파일 내려받기",
        data=make_printable_receipt(receipt),
        file_name="시장_게임_영수증.html",
        mime="text/html",
        use_container_width=True,
    )
    st.caption("HTML 파일을 브라우저에서 열어 영수증을 확인하거나 인쇄하세요.")


def render_cart(cart, student_name, editable=True, show_prices=False):
    st.markdown(
        f'<h3>🧺 {html.escape(student_name)}의 장바구니</h3>',
        unsafe_allow_html=True,
    )
    has_items = False
    for item in ITEMS:
        counts = cart[item["id"]]
        units = item_units(item, counts)
        if not units:
            continue
        has_items = True
        with st.container(border=True):
            st.markdown(f"**{item['emoji']} {item['name']}**")
            st.caption(
                f"낱개 {counts['single']}개 + 묶음 {counts['bundle']}개 "
                f"({item['bundle_size']}개씩) = {units}개"
            )
            if show_prices:
                st.markdown(
                    f'<div class="cart-unit-price">'
                    f'<span>낱개 가격</span>'
                    f'<strong>{won(item["price"])} / 개</strong></div>',
                    unsafe_allow_html=True,
                )
            if editable:
                remove_cols = st.columns(2)
                if counts["single"]:
                    remove_cols[0].button(
                        "− 낱개",
                        key=f"remove_single_{item['id']}",
                        on_click=remove_from_cart,
                        args=(item["id"], "single"),
                        use_container_width=True,
                    )
                if counts["bundle"]:
                    remove_cols[1].button(
                        "− 묶음",
                        key=f"remove_bundle_{item['id']}",
                        on_click=remove_from_cart,
                        args=(item["id"], "bundle"),
                        use_container_width=True,
                    )
    if not has_items:
        st.info("아직 담은 상품이 없어요. 왼쪽 가게에서 골라 보세요!")


st.markdown(
    """
    <div class="market-banner">
      <h1>🎪 알뜰살뜰 우리 동네 시장</h1>
      <b>상품 그림을 보고 낱개나 묶음을 골라 담아 보세요!</b>
    </div>
    """,
    unsafe_allow_html=True,
)
st.title("🛍️ 나만의 돈 관리 시장 게임")
st.subheader("초등학교 4학년 수학·사회 | 사고 싶은 물건을 고르고 똑똑하게 계산해요!")
if st.session_state.game_phase != "intro":
    render_market_music()
st.progress(
    {
        "intro": 0.0,
        "shopping": 0.2,
        "total_success": 0.4,
        "opportunity": 0.6,
        "opportunity_success": 0.8,
        "change": 0.9,
        "complete": 1.0,
    }[st.session_state.game_phase],
    text="게임 안내 → 상품 고르기 → 합계 계산 → 기회비용 → 거스름돈 → 영수증",
)

if st.session_state.game_phase == "shopping":
    current_total = cart_total(st.session_state.cart)
    if current_total > BUDGET:
        st.toast(
            f"예산을 넘었어요! 쓸 수 있는 돈은 {won(BUDGET)}이에요. "
            "장바구니에서 상품을 빼 주세요.",
            icon="🚨",
            duration="long",
        )

if st.session_state.game_phase == "intro":
    st.header("🎪 시장 게임에 오신 걸 환영해요!")
    with st.container(border=True):
        st.markdown("### 🎯 게임의 목적")
        st.write(
            "정해진 돈 안에서 사고 싶은 물건을 고르고, 물건값을 계산하면서 "
            "계획적으로 소비하는 방법을 배워요."
        )
        st.info(
            f"쓸 수 있는 돈은 최대 **{won(BUDGET)}**이에요. "
            "예산 안에서 상품을 고르면 되고, 꼭 딱 맞출 필요는 없어요."
        )

    st.markdown("### 🗺️ 게임은 이렇게 진행돼요")
    intro_columns = st.columns(2)
    with intro_columns[0]:
        st.markdown("**1. 시장 구경하기**")
        st.write(
            f"상품을 낱개나 묶음으로 담아 {won(BUDGET)} 예산 안에서 골라요. "
            "묶음 가격은 낱개 가격과 개수를 곱해 직접 계산해요."
        )
        st.markdown("**2. 합계 계산하기**")
        st.write(
            "장바구니에 담긴 상품값을 모두 더해 입력해요. "
            "정답을 맞혀야 다음 퀘스트로 갈 수 있어요."
        )
        st.markdown("**3. 기회비용 생각하기**")
        st.write("내가 산 물건을 고르면서 포기한 것 중 무엇이 가장 아쉬운지 골라요.")
    with intro_columns[1]:
        st.markdown("**4. 거스름돈 구하기**")
        st.write(
            f"물건값을 맞힌 뒤, 계산대에 내는 {won(CASH_TO_PAY)}에서 "
            "물건값을 빼 거스름돈을 계산해요."
        )
        st.markdown("**5. 영수증 확인하기**")
        st.write("퀘스트를 마치면 소비 내역과 남은 예산이 담긴 영수증을 확인해요.")
        st.warning(
            "계산한 합계와 거스름돈을 직접 입력해야 정답을 확인할 수 있어요. "
            "틀려도 다시 계산하면 돼요!"
        )

    st.text_input(
        "선생님께 공유할 영수증에 표시할 이름을 입력해 주세요",
        key="student_name_input",
        max_chars=30,
        placeholder="예: 민준",
    )
    student_name = st.session_state.get("student_name_input", "").strip()
    if not student_name:
        st.caption("이름을 입력하면 게임을 시작할 수 있어요.")
    if st.button(
        "시장 게임 시작하기",
        type="primary",
        use_container_width=True,
        disabled=not student_name,
    ):
        st.session_state.student_name = student_name
        st.session_state.game_phase = "shopping"
        st.rerun()

else:
    student_name = st.session_state.get("student_name", "친구")
    with st.container(border=True):
        st.markdown("### 📣 오늘의 시장 미션")
        st.write(
            "학교 축제에서 쓸 물건을 사러 왔어요. "
            f"쓸 수 있는 돈은 최대 **{won(BUDGET)}**이고, 계산대에 "
            f"**{won(CASH_TO_PAY)}**을 낼 거예요."
        )
        st.info(
            f"쓸 수 있는 돈은 최대 {won(BUDGET)}이에요. "
            "꼭 예산을 딱 맞출 필요는 없어요. 상품을 고르고 합계와 거스름돈을 직접 계산해 보세요!"
        )

if st.session_state.game_phase == "shopping":
    student_name = st.session_state.student_name
    cart = st.session_state.cart
    total = cart_total(cart)
    st.header("🛍️ 시장에서 상품을 골라요")
    st.markdown(
        '<div class="market-banner"><b>🏪 싱싱가게 · 문구가게 · 놀이가게</b>'
        "　낱개 그림과 상자에 담긴 묶음 그림을 비교해 골라 보세요.</div>",
        unsafe_allow_html=True,
    )
    product_columns = st.columns(4)
    for index, item in enumerate(ITEMS):
        with product_columns[index % 4]:
            with st.container(border=True):
                bundle_icons = "".join(
                    f'<span>{item["emoji"]}</span>'
                    for _ in range(item["bundle_size"])
                )
                st.markdown(
                    f'<div class="product-options">'
                    f'<div class="product-option single" '
                    f'style="background:{item["color"]}" role="img" '
                    f'aria-label="{item["name"]} 낱개 그림">'
                    f'<span class="product-emoji">{item["emoji"]}</span>'
                    '<span class="product-option-label">낱개 1개</span></div>'
                    f'<div class="product-option bundle" role="img" '
                    f'aria-label="{item["name"]} {item["bundle_size"]}개 묶음 그림">'
                    f'<span class="bundle-items" aria-hidden="true" '
                    f'style="grid-template-columns:repeat('
                    f'{min(item["bundle_size"], 4)}, 1fr)">{bundle_icons}</span>'
                    f'<span class="product-option-label">묶음 ×{item["bundle_size"]}</span>'
                    "</div></div>",
                    unsafe_allow_html=True,
                )
                st.markdown(f"**{item['name']}**")
                st.markdown(
                    f'<div class="product-price">'
                    f'<div><span>낱개 가격</span>'
                    f'<strong>{won(item["price"])} / 개</strong></div>'
                    f'<div><span>묶음 수량</span>'
                    f'<strong>{item["bundle_size"]}개</strong></div></div>',
                    unsafe_allow_html=True,
                )
                single_col, bundle_col = st.columns(2)
                single_col.button(
                    "+ 낱개",
                    key=f"add_single_{item['id']}",
                    on_click=add_to_cart,
                    args=(item["id"], "single"),
                    use_container_width=True,
                )
                bundle_col.button(
                    "+ 묶음",
                    key=f"add_bundle_{item['id']}",
                    on_click=add_to_cart,
                    args=(item["id"], "bundle"),
                    use_container_width=True,
                )

    cart_col, calculation_col = st.columns([1.3, 1])
    with cart_col:
        render_cart(cart, student_name, show_prices=True)
        if total > BUDGET:
            st.warning(
                f"예산을 {won(total - BUDGET)} 넘었어요. 장바구니에서 상품을 빼 주세요."
            )
        else:
            st.caption(
                f"{won(BUDGET)} 예산 안에서 골라 보세요. "
                "예산을 꼭 딱 맞출 필요는 없어요."
            )

    with calculation_col:
        st.header(f"🎯 퀘스트 1: {student_name}의 합계 계산")
        with st.container(border=True):
            st.markdown("### 🧮 합계를 계산해 보세요")
            st.caption(
                "장바구니의 낱개 가격과 수량을 이용해 합계를 입력하세요. "
                "정답을 맞히기 전에는 "
                "총액을 공개하지 않아요."
            )
            selected_items = [
                item for item in ITEMS if item_units(item, cart[item["id"]]) > 0
            ]
            if not selected_items:
                st.info("먼저 시장에서 상품을 하나 이상 골라 주세요.")
            elif total > BUDGET:
                st.caption("장바구니를 예산 안으로 조정한 뒤 합계를 입력해 주세요.")
            else:
                with st.form("total_form"):
                    total_answer = st.number_input(
                        "내가 계산한 합계 (원)",
                        min_value=0,
                        max_value=BUDGET * 10,
                        step=100,
                        key="total_answer",
                    )
                    total_submitted = st.form_submit_button("합계 정답 확인")

                if total_submitted:
                    if total_answer != total:
                        st.error("아직 정답이 아니에요. 상품 가격과 수량을 다시 계산해 보세요.")
                    else:
                        st.session_state.saved_cart = {
                            item["id"]: cart[item["id"]].copy() for item in ITEMS
                        }
                        st.session_state.game_phase = "total_success"
                        st.rerun()

elif st.session_state.game_phase == "total_success":
    student_name = st.session_state.student_name
    total = cart_total(st.session_state.saved_cart)
    st.header("🎉 퀘스트 1 성공!")
    st.success(
        f"{student_name}님, 합계 계산이 맞았어요! "
        f"장바구니 합계는 **{won(total)}**입니다."
    )
    st.write("이제 어떤 물건을 포기했는지 생각하는 다음 퀘스트로 가 볼까요?")
    if st.button("다음 퀘스트: 기회비용", type="primary"):
        st.session_state.game_phase = "opportunity"
        st.rerun()

elif st.session_state.game_phase == "opportunity":
    student_name = st.session_state.student_name
    cart = st.session_state.saved_cart
    total = cart_total(cart)
    unselected_items = [
        item for item in ITEMS if item_units(item, cart[item["id"]]) == 0
    ]
    st.header("🎯 퀘스트 2: 포기한 대안을 찾아라!")
    st.success(f"합계 정답 확인 완료: {won(total)}")
    st.markdown("### 💡 기회비용이란?")
    st.info(
        "하나를 선택하면서 포기한 것 중 **가장 아쉬운 하나의 가치**가 "
        "기회비용이에요. 포기한 물건을 모두 더한 값이 아니라, "
        "그중 가장 갖고 싶었던 하나를 생각해요."
    )
    st.markdown("#### 🍢 예를 들어 볼까요?")
    st.write(
        "1,000원으로 맛있는 떡볶이를 사 먹으면 같은 돈으로 살 수 있었던 "
        "딱지나 학용품은 포기해야 해요. 그중 내가 가장 갖고 싶었던 딱지의 "
        "가치가 떡볶이를 선택하면서 생긴 기회비용이에요."
    )
    st.markdown("#### 🌱 기회비용을 생각하면 좋은 점")
    st.markdown(
        "- **충동구매와 후회를 줄일 수 있어요.** 물건을 고르기 전에 "
        "“이걸 사면 내가 제일 갖고 싶던 것을 못 사도 괜찮을까?” 하고 "
        "한 번 더 생각하게 돼요.\n"
        "- **나에게 중요한 것을 알 수 있어요.** 남들이 산다고 따라 사기보다, "
        "내가 포기하는 것보다 더 큰 기쁨을 주는 물건을 고를 수 있어요."
    )
    st.markdown("#### 내가 고른 상품을 다시 살펴봐요")
    render_cart(cart, student_name, editable=False)
    st.markdown("#### 가장 아쉽게 포기한 물건은 무엇인가요?")
    if unselected_items:
        opportunity_options = [
            "선택해 주세요",
            *[item["name"] for item in unselected_items],
        ]
        if st.session_state.opportunity_cost_choice not in opportunity_options:
            st.session_state.opportunity_cost_choice = "선택해 주세요"
        st.selectbox(
            "사지 않은 물건 중 하나를 골라 보세요",
            opportunity_options,
            key="opportunity_cost_choice",
        )
        if st.button("이 대안을 선택하고 확인", type="primary"):
            if st.session_state.opportunity_cost_choice == "선택해 주세요":
                st.warning("포기한 물건을 하나 선택해 주세요.")
            else:
                st.session_state.saved_opportunity_cost = (
                    st.session_state.opportunity_cost_choice
                )
                st.session_state.game_phase = "opportunity_success"
                st.rerun()
    else:
        st.warning("포기한 대안이 없어요. 새 게임에서 상품을 다르게 골라 보세요.")

elif st.session_state.game_phase == "opportunity_success":
    student_name = st.session_state.student_name
    opportunity_cost = st.session_state.saved_opportunity_cost
    forgone_item = ITEMS_BY_NAME[opportunity_cost]
    st.header("🎉 퀘스트 2 성공!")
    st.success(
        f"{student_name}님은 이번에 포기한 대안으로 "
        f"**{opportunity_cost}**을(를) 골랐어요."
    )
    st.write(
        "기회비용은 포기한 것 중 가장 아쉬운 선택이에요. "
        "어떤 대안이 아쉬운지는 사람마다 다를 수 있어요."
    )
    st.caption(f"{opportunity_cost} 낱개 가격: {won(forgone_item['price'])}")
    if st.button("다음 퀘스트: 거스름돈 계산", type="primary"):
        st.session_state.game_phase = "change"
        st.rerun()

elif st.session_state.game_phase == "change":
    student_name = st.session_state.student_name
    cart = st.session_state.saved_cart
    total = cart_total(cart)
    st.header(f"🎯 퀘스트 3: {student_name}의 거스름돈 계산")
    st.write(
        f"물건값은 **{won(total)}**이고, 계산대에 **{won(CASH_TO_PAY)}**을 냈어요. "
        "거스름돈은 얼마일까요?"
    )
    st.caption("낸 돈에서 물건값을 빼면 거스름돈을 알 수 있어요.")
    with st.form("change_form"):
        change_answer = st.number_input(
            "내가 계산한 거스름돈 (원)",
            min_value=0,
            max_value=CASH_TO_PAY,
            step=100,
            key="change_answer",
        )
        change_submitted = st.form_submit_button("거스름돈 확인하고 구매 완료")

    if change_submitted:
        correct_change = CASH_TO_PAY - total
        if change_answer != correct_change:
            st.error(f"다시 계산해 봐요. 거스름돈은 {won(correct_change)}이에요.")
        else:
            st.session_state.game_phase = "complete"
            st.rerun()

elif st.session_state.game_phase == "complete":
    student_name = st.session_state.student_name
    cart = st.session_state.saved_cart
    total = cart_total(cart)
    opportunity_cost = st.session_state.get("saved_opportunity_cost", "")
    receipt = make_receipt(cart, total, opportunity_cost, student_name)

    st.header(f"🎉 {student_name}님 구매 완료! 소비를 돌아봐요")
    st.success(
        f"합계 {won(total)}과 거스름돈 {won(CASH_TO_PAY - total)}을 "
        "모두 맞혔어요!"
    )
    savings = BUDGET - total
    if savings:
        st.markdown(
            f'<div class="savings-card">'
            f'<div class="savings-wallet" role="img" '
            f'aria-label="{won(savings)}이 지갑에 들어가는 그림">'
            '<div class="wallet-body"></div>'
            f'<div class="saving-bill">{won(savings)}</div>'
            '<div class="wallet-front"></div>'
            '<div class="wallet-clasp"></div></div>'
            '<div><h3>저축 완료!</h3>'
            f'<p><strong>{won(savings)}</strong>이 지갑에 저축되었어요.</p></div>'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        st.info("예산을 모두 사용했어요. 이번에는 저축한 돈이 없어요.")
    st.markdown("### 🧺 나의 장바구니")
    render_cart(cart, student_name, editable=False, show_prices=True)
    st.markdown("### 🔎 나의 소비 분석")
    st.write(f"- 처음 예산 {won(BUDGET)} 중 {won(total)}을 썼어요.")
    if savings:
        st.write(f"- 남은 거스름돈 **{won(savings)}**은 저축했어요.")
    else:
        st.write("- 남은 돈이 없어 저축한 돈은 없어요.")
    if opportunity_cost:
        forgone_item = ITEMS_BY_NAME[opportunity_cost]
        st.write(
            f"- 이번에 가장 아쉬워하며 포기한 대안은 "
            f"**{opportunity_cost}**({won(forgone_item['price'])} / 개)예요."
        )
    st.info(
        "오늘 시장 게임은 끝났지만, 다음에 물건을 살 때도 생각해 보세요. "
        "**“내가 지금 포기하는 기회비용보다 이 물건이 더 가치가 있을까?”**"
    )
    if st.button("🧾 영수증 확인하기", type="primary"):
        show_receipt_dialog(receipt)

    if st.button("새 게임 시작"):
        for key in (
            "total_answer",
            "change_answer",
            "saved_cart",
            "saved_opportunity_cost",
        ):
            st.session_state.pop(key, None)
        st.session_state.cart = {
            item["id"]: {"single": 0, "bundle": 0} for item in ITEMS
        }
        st.session_state.opportunity_cost_choice = "선택해 주세요"
        st.session_state.game_phase = "intro"
        st.rerun()
