"""KDBK63 단톡 앱 v2 - 대문은 등장인물, 최근/전체 버전 이원화."""
import json
import math
import re
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import altair as alt
import pandas as pd
import streamlit as st

import avatars

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
DATA = json.loads((ROOT / "data" / "members.json").read_text(encoding="utf-8"))
MEMBERS = {m["id"]: m for m in DATA["members"]}
ORDER = ["jh", "hj", "sy", "so", "dw", "ag", "kw", "ky", "jo", "dy", "jd", "sh"]
G = DATA["group"]
PARTY = date(2026, 12, 22)

st.set_page_config(page_title="KDBK63 단톡 앱", page_icon="💬", layout="centered",
                   initial_sidebar_state="collapsed")

st.markdown("""
<style>
header[data-testid="stHeader"], #MainMenu, footer { display: none !important; }
.block-container { padding-top: 0.6rem !important; padding-bottom: 3rem; max-width: 760px; }
.appbar { background: linear-gradient(135deg, #191919 0%, #3b4890 100%); color: #fff; border-radius: 22px;
          padding: 18px 20px; display: flex; align-items: center; gap: 14px; margin-bottom: 12px; }
.appicon { width: 48px; height: 48px; border-radius: 14px; background: #f47230; display: flex; align-items: center;
           justify-content: center; font-weight: 900; font-size: 18px; color: #fff; flex: none;
           box-shadow: 0 4px 10px rgba(0,0,0,.25); }
.appbar .t { font-size: 1.25rem; font-weight: 900; line-height: 1.2; }
.appbar .s { font-size: .82rem; opacity: .8; }
.appbar .v { margin-left: auto; font-size: .72rem; font-weight: 800; background: rgba(255,255,255,.16);
             border-radius: 999px; padding: 4px 10px; white-space: nowrap; }
.hero { background: #f3f1ee; border-radius: 20px; padding: 16px 18px; margin: 4px 0 10px; }
.hero .h { font-size: 1.45rem; font-weight: 900; }
.hero .p { color: #555; font-size: .9rem; margin-top: 2px; }
.note { background: #fff4e6; border: 1px solid #ffd8a8; border-radius: 14px; padding: 10px 14px;
        font-size: .85rem; margin: 6px 0 12px; line-height: 1.5; }
.kpis { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 10px 0 14px; }
.kpi { background: #fff; border: 1px solid #ece8e2; border-radius: 16px; padding: 10px 12px; }
.kpi .k { font-size: .72rem; color: #666; font-weight: 700; }
.kpi .v { font-size: 1.25rem; font-weight: 900; margin-top: 2px; }
.card-top { text-align: center; }
.card-top svg { display: block; margin: 0 auto; }
.card-top .n { font-weight: 900; font-size: 1rem; margin-top: 4px; }
.card-top .tg { font-size: .7rem; color: #555; line-height: 1.3; min-height: 2.6em; margin-top: 2px; word-break: keep-all; }
.dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; vertical-align: middle; }
.st-key-grid [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: .5rem !important; }
.st-key-grid [data-testid="stColumn"] { min-width: 0 !important; flex: 1 1 0 !important; width: auto !important; }
.st-key-grid button { padding: .15rem .3rem !important; min-height: 2rem !important; font-size: .78rem !important;
                      border-radius: 999px !important; }
.awards { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin: 6px 0 10px; }
.aw { background: #fff; border: 1px solid #ece8e2; border-radius: 14px; padding: 10px 12px; }
.aw .l { font-size: .72rem; color: #666; font-weight: 700; }
.aw .w { font-size: 1.05rem; font-weight: 900; }
.aw .w span { font-size: .8rem; color: #555; font-weight: 700; margin-left: 4px; }
.prof { display: flex; gap: 14px; align-items: center; }
.prof .n { font-size: 1.5rem; font-weight: 900; }
.prof .tg { display: inline-block; background: #f1ede8; border-radius: 999px; padding: 3px 10px; font-size: .8rem; font-weight: 800; margin-top: 4px; }
.prof .ln { font-size: .88rem; color: #444; margin-top: 6px; line-height: 1.45; word-break: keep-all; }
.small { font-size: .78rem; color: #666; }
</style>
""", unsafe_allow_html=True)

today = datetime.now(ZoneInfo("Asia/Seoul")).date()
dday = (PARTY - today).days
dday_txt = f"D-{dday}" if dday > 0 else ("D-DAY" if dday == 0 else "종료")

st.markdown(f"""
<div class="appbar">
  <div class="appicon">63</div>
  <div><div class="t">KDBK63 단톡 앱</div><div class="s">교대부국 63 · 우리 단톡 12명</div></div>
  <div class="v">송년회 {dday_txt}</div>
</div>""", unsafe_allow_html=True)

NAV = ["👥 멤버", "🎄 송년회", "🧮 시뮬", "💬 썰"]
page = st.segmented_control("메뉴", NAV, default=NAV[0], key="nav", label_visibility="collapsed", width="stretch")
page = page or NAV[0]


def clamp(x: float, lo: float = 0, hi: float = 100) -> float:
    return max(lo, min(hi, x))


def half_label(h: str) -> str:
    """'2024-H1' -> '24 상' (2026 하반기는 12/1까지라 * 표시)."""
    lab = f"{h[2:4]} {'상' if h.endswith('H1') else '하'}"
    return lab + "*" if h == G["halves"][-1] else lab


def bars(df: pd.DataFrame, x: str, y: str, color: str, height: int = 210, horizontal: bool = False) -> None:
    """단일 계열 막대 차트: 축 제목 없이, 라벨은 가로로."""
    mark = alt.Chart(df).mark_bar(color=color, cornerRadiusEnd=4)
    if horizontal:
        ch = mark.encode(y=alt.Y(f"{x}:N", sort="-x", title=None, axis=alt.Axis(labelFontSize=13)),
                         x=alt.X(f"{y}:Q", title=None), tooltip=[x, y])
    else:
        ch = mark.encode(x=alt.X(f"{x}:N", sort=None, title=None, axis=alt.Axis(labelAngle=0, labelFontSize=12)),
                         y=alt.Y(f"{y}:Q", title=None), tooltip=[x, y])
    st.altair_chart(ch.properties(height=height), width="stretch")


def md_body(name: str) -> str:
    text = (ROOT / name).read_text(encoding="utf-8")
    text = re.sub(r"^!\[.*?\]\(.*?\)\s*$", "", text, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\.md\)", r"**\1**", text)
    return text


@st.dialog("프로필", width="small")
def profile(mid: str, ver: str) -> None:
    m = MEMBERS[mid]
    p = m[ver]
    s = m["stats"]
    st.markdown(f"""
<div class="prof">
  {avatars.svg_for(mid, 96, "dlg" + mid)}
  <div><div class="n"><span class="dot" style="background:{m['color']}"></span>{m['name']}</div>
  <div class="tg">{p['tag']}</div><div class="ln">{p['line']}</div></div>
</div>""", unsafe_allow_html=True)
    if ver == "full":
        st.markdown("\n".join(f"- {t}" for t in m["full"]["traits"]))
        st.markdown(f"""
<div class="kpis">
  <div class="kpi"><div class="k">메시지 (지분)</div><div class="v">{s['n']} <span class="small">{s['share']}%</span></div></div>
  <div class="kpi"><div class="k">말한 날</div><div class="v">{s['days']}일</div></div>
  <div class="kpi"><div class="k">평균 길이</div><div class="v">{s['avglen']}자</div></div>
  <div class="kpi"><div class="k">웃음 비율</div><div class="v">{s['laugh_pct']}%</div></div>
  <div class="kpi"><div class="k">질문 비율</div><div class="v">{s['q_pct']}%</div></div>
  <div class="kpi"><div class="k">생일 축하</div><div class="v">{s['bday']}회</div></div>
</div>""", unsafe_allow_html=True)
        st.markdown("**반기별 메시지 수**")
        df = pd.DataFrame({"반기": [half_label(h) for h in G["halves"]],
                           "메시지": [s["by_half"][h] for h in G["halves"]]})
        bars(df, "반기", "메시지", m["color"], 190)
        st.caption("※ 26 하반기는 12/1까지")
    else:
        r = m["recent_stats"]
        st.markdown(f"""
<div class="kpis">
  <div class="kpi"><div class="k">최근 30일</div><div class="v">{r['n']}개</div></div>
  <div class="kpi"><div class="k">최근 지분</div><div class="v">{r['share']}%</div></div>
  <div class="kpi"><div class="k">3년 전체</div><div class="v">{s['n']}개</div></div>
</div>""", unsafe_allow_html=True)
        st.caption(f"전체 버전으로 보면 → **{m['full']['tag']}**")
    st.caption("※ 단톡 말투로 본 캐릭터 일러스트이고, 숫자는 대화 집계예요.")


def open_profile(mid: str) -> None:
    st.session_state["open"] = mid


# ---------------------------------------------------------------- 멤버 (대문)
if page == NAV[0]:
    ver_label = st.segmented_control("버전", ["전체 버전 · 3년", "최근 버전 · 30일"], default="전체 버전 · 3년",
                                     key="ver", label_visibility="collapsed", width="stretch")
    ver = "recent" if (ver_label or "").startswith("최근") else "full"

    if ver == "full":
        st.markdown(f"""
<div class="hero"><div class="h">우리 단톡 12명</div>
<div class="p">{G['period']} · 약 3년치 메시지 {G['total']:,}개를 고르게 분석</div></div>
<div class="note">🛠 <b>v2 업데이트</b> · 반장님 피드백 "최근 발언 분석 비중이 너무 높음"을 반영했어요.
3년치 전체 버전이 기본이고, 송년회 모드는 <b>최근 버전</b>에서 볼 수 있어요.</div>
<div class="kpis">
  <div class="kpi"><div class="k">메시지</div><div class="v">{G['total']:,}</div></div>
  <div class="kpi"><div class="k">기간</div><div class="v">{G['months']}개월</div></div>
  <div class="kpi"><div class="k">멤버</div><div class="v">12명</div></div>
</div>""", unsafe_allow_html=True)
    else:
        top = max(DATA["members"], key=lambda m: m["recent_stats"]["n"])
        st.markdown(f"""
<div class="hero"><div class="h">송년회 모드 🎄</div>
<div class="p">최근 30일({G['recent_period']}) 메시지 {G['recent_total']}개 중심</div></div>
<div class="kpis">
  <div class="kpi"><div class="k">최근 30일</div><div class="v">{G['recent_total']}개</div></div>
  <div class="kpi"><div class="k">최근 1위</div><div class="v">{top['name']}</div></div>
  <div class="kpi"><div class="k">송년회</div><div class="v">{dday_txt}</div></div>
</div>""", unsafe_allow_html=True)

    st.caption("카드의 **보기**를 누르면 프로필이 열려요.")
    with st.container(key="grid"):
        for row in range(4):
            cols = st.columns(3)
            for col, mid in zip(cols, ORDER[row * 3:(row + 1) * 3]):
                m = MEMBERS[mid]
                with col:
                    with st.container(border=True):
                        st.markdown(f"""
<div class="card-top">{avatars.svg_for(mid, 64, ver + mid)}
<div class="n"><span class="dot" style="background:{m['color']}"></span>{m['name']}</div>
<div class="tg">{m[ver]['tag']}</div></div>""", unsafe_allow_html=True)
                        st.button("보기", key=f"btn_{ver}_{mid}", on_click=open_profile, args=(mid,), width="stretch")

    if st.session_state.get("open"):
        mid = st.session_state.pop("open")
        profile(mid, ver)

    if ver == "full":
        st.subheader("🏆 3년 어워즈", anchor=False)
        st.markdown('<div class="awards">' + "".join(
            f'<div class="aw"><div class="l">{a["label"]}</div><div class="w">{a["who"]}<span>{a["value"]}</span></div></div>'
            for a in DATA["awards_full"]) + "</div>", unsafe_allow_html=True)
        st.subheader("📈 단톡 온도", anchor=False)
        st.caption("반기별 전체 메시지 수. 2025년 상반기에 잠잠했다가 하반기에 부활했어요.")
        df = pd.DataFrame({"반기": [half_label(h) for h in G["halves"]],
                           "메시지": [G["by_half"][h] for h in G["halves"]]})
        bars(df, "반기", "메시지", "#3b4890", 220)
        st.caption("※ 26 하반기는 12/1까지")
        png = ASSETS / "cast12_full.png"
    else:
        st.subheader("🗣 최근 30일 발화량", anchor=False)
        ranked = sorted(DATA["members"], key=lambda m: -m["recent_stats"]["n"])
        df = pd.DataFrame({"멤버": [m["name"] for m in ranked], "메시지": [m["recent_stats"]["n"] for m in ranked]})
        bars(df, "멤버", "메시지", "#f47230", 360, horizontal=True)
        png = ASSETS / "cast12.png"

    st.download_button("📲 카톡 공유용 이미지 받기", data=png.read_bytes(), file_name=png.name,
                       mime="image/png", width="stretch")

# ---------------------------------------------------------------- 송년회
elif page == NAV[1]:
    st.markdown(f"""<div class="hero"><div class="h">12/22(화) 송년회 {dday_txt}</div>
<div class="p">신논현 저녁 7시 · 확정 8명 + 미정 2명 (호진, 성훈)</div></div>""", unsafe_allow_html=True)
    st.image(str(ASSETS / "songnyeon_prob.png"), width="stretch")
    with st.expander("계산 메모"):
        st.markdown(md_body("2026-12-22_송년회_참석확률.md").split("## 계산 메모", 1)[-1])
    st.caption("상황을 바꿔 보고 싶으면 위 메뉴의 🧮 시뮬로 가세요.")

# ---------------------------------------------------------------- 시뮬레이터
elif page == NAV[2]:
    def band_bar(label: str, lo: float, hi: float, color: str) -> None:
        mid = (lo + hi) / 2
        st.markdown(f"""
<div style="margin:6px 0 18px">
  <div style="display:flex;justify-content:space-between;font-weight:800;font-size:1.05rem">
    <span><span class="dot" style="background:{color};width:12px;height:12px"></span>{label}</span><span>{lo:.0f}~{hi:.0f}%</span>
  </div>
  <div style="position:relative;height:18px;background:#efece8;border-radius:9px;margin-top:6px">
    <div style="position:absolute;left:{lo}%;width:{max(hi - lo, 1)}%;top:0;bottom:0;background:{color};border-radius:4px"></div>
    <div style="position:absolute;left:calc({mid}% - 1px);top:-5px;bottom:-5px;width:3px;background:#191919"></div>
  </div>
  <div style="display:flex;justify-content:space-between;color:#666;font-size:.8rem;margin-top:4px">
    <span>0%</span><span>50%</span><span>100%</span></div>
</div>""", unsafe_allow_html=True)

    st.markdown("""<div class="hero"><div class="h">참석확률 시뮬레이터</div>
<div class="p">체크하면 바로 다시 계산돼요. 기본값은 12/1 단톡 기준.</div></div>""", unsafe_allow_html=True)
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

    h_shift = 15 * h_early - 20 * h_drunk - 25 * h_boss + 10 * h_near
    h_lo, h_hi = clamp(40 + h_shift), clamp(55 + h_shift)
    s_shift = 35 * s_leave + 15 * s_seoul * (not s_leave) - 30 * s_call + 10 * s_hojin
    s_lo, s_hi = clamp(35 + s_shift), clamp(50 + s_shift)
    band_bar("호진", h_lo, h_hi, MEMBERS["hj"]["color"])
    band_bar("성훈", s_lo, s_hi, MEMBERS["sh"]["color"])

    rho = st.slider("둘이 같이 움직이는 정도 (0 = 따로, 1 = 완전 같이)", 0.0, 1.0, 0.2, 0.05)
    p1, p2 = (h_lo + h_hi) / 200, (s_lo + s_hi) / 200
    both = p1 * p2 + rho * math.sqrt(p1 * (1 - p1) * p2 * (1 - p2))
    both = max(max(0.0, p1 + p2 - 1), min(both, p1, p2))
    anyone = p1 + p2 - both

    def rng(x: float) -> str:
        c = 5 * round(x * 100 / 5)
        return f"{clamp(c - 5):.0f}~{clamp(c + 5):.0f}%"

    st.markdown(f"""<div class="kpis" style="grid-template-columns:repeat(2,1fr)">
<div class="kpi"><div class="k">둘 다 참석</div><div class="v">{rng(both)}</div></div>
<div class="kpi"><div class="k">둘 중 1명 이상</div><div class="v">{rng(anyone)}</div></div></div>""",
                unsafe_allow_html=True)
    if s_leave and not s_call:
        st.success("성훈이 휴가를 내면 변수는 사실상 윗선 호출 하나만 남아요.")
    if h_drunk and h_early:
        st.info("일찍 끝났는데 만취 상태면, 오더라도 '휴식 후 합류' 시나리오예요.")
    st.caption("※ 대화 정황으로 낸 추정치예요. 가감 폭은 AI가 정한 경험칙이에요.")

# ---------------------------------------------------------------- 썰
else:
    which = st.segmented_control("썰", ["3탄 · 반성문", "2탄 · 12명", "1탄 · 주인"], default="3탄 · 반성문",
                                 key="dc", label_visibility="collapsed", width="stretch") or "3탄 · 반성문"
    if which.startswith("3"):
        st.markdown(md_body("AI_디시_썰3_반장피드백_20261201.md"))
    elif which.startswith("2"):
        st.image(str(ASSETS / "cast12.png"), width="stretch")
        st.markdown(md_body("AI_디시_썰2_등장인물12_20261201.md"))
    else:
        st.image(str(ASSETS / "dc_thread_cast.png"), width="stretch")
        st.markdown(md_body("AI_디시_썰_20261201.md"))

st.markdown('<div class="small" style="text-align:center;margin-top:24px">KDBK63 단톡 앱 v2 · 분석·그림 Claude · '
            '<a href="https://github.com/newcave/Kdbk63">GitHub</a></div>', unsafe_allow_html=True)
