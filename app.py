"""KDBK63 송년회 AI 분석 - Streamlit 앱."""
import math
import re
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

st.set_page_config(page_title="KDBK63 송년회 AI 분석", page_icon="🎄", layout="centered")


def md_body(name: str) -> str:
    """md 파일을 읽어 이미지 줄을 빼고, 레포 내부 링크는 탭 이름으로 바꾼다."""
    text = (ROOT / name).read_text(encoding="utf-8")
    text = re.sub(r"^!\[.*?\]\(.*?\)\s*$", "", text, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\.md\)", r"**\1** 탭", text)
    return text


def clamp(x: float, lo: float = 0, hi: float = 100) -> float:
    return max(lo, min(hi, x))


def band_bar(label: str, lo: float, hi: float, color: str) -> None:
    mid = (lo + hi) / 2
    st.markdown(
        f"""
<div style="margin:6px 0 18px">
  <div style="display:flex;justify-content:space-between;font-weight:700;font-size:1.05rem">
    <span><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:{color};margin-right:6px"></span>{label}</span>
    <span>{lo:.0f}~{hi:.0f}%</span>
  </div>
  <div style="position:relative;height:18px;background:#efece8;border-radius:9px;margin-top:6px">
    <div style="position:absolute;left:{lo}%;width:{max(hi - lo, 1)}%;top:0;bottom:0;background:{color};border-radius:4px"></div>
    <div style="position:absolute;left:calc({mid}% - 1px);top:-5px;bottom:-5px;width:3px;background:#191919"></div>
  </div>
  <div style="display:flex;justify-content:space-between;color:#666;font-size:.8rem;margin-top:4px">
    <span>0%</span><span>50%</span><span>100%</span>
  </div>
</div>""",
        unsafe_allow_html=True,
    )


st.caption("KDBK63 · 단톡 2년치 대화 기반 AI 분석")
st.title("송년회 참석확률 🎄")
st.write("12/22(화) 신논현 저녁 7시 · 확정 8명 + 미정 2명 (호진, 성훈)")

tab_prob, tab_whatif, tab_cast, tab_dc1, tab_dc2 = st.tabs(
    ["📊 분석", "🧮 시뮬레이터", "👥 등장인물", "💬 썰 1탄", "💬 썰 2탄"]
)

with tab_prob:
    st.image(str(ASSETS / "songnyeon_prob.png"), width="stretch")
    with st.expander("계산 메모"):
        st.markdown(md_body("2026-12-22_송년회_참석확률.md").split("## 계산 메모", 1)[-1])

with tab_whatif:
    st.subheader("상황이 바뀌면 확률도 바뀐다")
    st.write("체크하면 참석확률 범위가 바로 다시 계산돼요. 기본값은 12/1 단톡 기준이에요.")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**🧑‍⚕️ 호진**")
        h_early = st.checkbox("낮술 모임이 일찍 파함", key="h1")
        h_drunk = st.checkbox("이미 만취 상태", key="h2")
        h_boss = st.checkbox("높은 분이 합류함", key="h3")
        h_near = st.checkbox("2차를 압구정 근처로 잡아 줌", key="h4")
    with c2:
        st.markdown("**🧑‍💻 성훈**")
        s_leave = st.checkbox("22일 휴가 냄", key="s1")
        s_seoul = st.checkbox("그날 서울 회의 잡힘", key="s2")
        s_call = st.checkbox("윗선 호출 옴", key="s3")
        s_hojin = st.checkbox("호진 합류 확정 소식", key="s4")

    h_lo, h_hi = 40.0, 55.0
    h_shift = 15 * h_early - 20 * h_drunk - 25 * h_boss + 10 * h_near
    h_lo, h_hi = clamp(h_lo + h_shift), clamp(h_hi + h_shift)

    s_lo, s_hi = 35.0, 50.0
    s_shift = 35 * s_leave + 15 * s_seoul * (not s_leave) - 30 * s_call + 10 * s_hojin
    s_lo, s_hi = clamp(s_lo + s_shift), clamp(s_hi + s_shift)

    band_bar("호진", h_lo, h_hi, "#f47230")
    band_bar("성훈", s_lo, s_hi, "#257de0")

    rho = st.slider("둘이 같이 움직이는 정도 (0 = 따로, 1 = 완전 같이)", 0.0, 1.0, 0.2, 0.05)

    def joint(p1: float, p2: float) -> tuple[float, float]:
        p1, p2 = p1 / 100, p2 / 100
        both = p1 * p2 + rho * math.sqrt(p1 * (1 - p1) * p2 * (1 - p2))
        both = max(max(0.0, p1 + p2 - 1), min(both, p1, p2))
        return both * 100, (p1 + p2 - both) * 100

    both, anyone = joint((h_lo + h_hi) / 2, (s_lo + s_hi) / 2)

    def rng(x: float) -> str:
        c = 5 * round(x / 5)
        return f"{clamp(c - 5):.0f}~{clamp(c + 5):.0f}%"

    m1, m2 = st.columns(2)
    m1.metric("둘 다 참석", rng(both))
    m2.metric("둘 중 1명 이상", rng(anyone))

    if s_leave and not s_call:
        st.success("성훈이 휴가를 내면 변수는 사실상 윗선 호출 하나만 남아요.")
    if h_drunk and h_early:
        st.info("일찍 끝났는데 만취 상태면, 오더라도 '뒷방 휴식 후 합류' 시나리오예요.")
    st.caption("※ 대화 정황으로 낸 추정치이고 예측이 아니에요. 가감 폭은 AI가 정한 경험칙이에요.")

with tab_cast:
    st.image(str(ASSETS / "cast12.png"), width="stretch")
    st.caption("캐릭터는 실제 얼굴이 아니라 단톡 말투로 본 '느낌' 일러스트예요.")

with tab_dc1:
    st.image(str(ASSETS / "dc_thread_cast.png"), width="stretch")
    st.markdown(md_body("AI_디시_썰_20261201.md"))

with tab_dc2:
    st.markdown(md_body("AI_디시_썰2_등장인물12_20261201.md"))

st.divider()
st.caption("분석·그림: Claude · 2026.12.1 · 소스: github.com/newcave/Kdbk63")
