"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  H-Safe Loop  ·  세이프티 원클릭
  Premium Industrial Safety Platform
  2026 화성특례시 산업안전 아이디어 공모전
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import time
import random
from datetime import date, timedelta

# ── Streamlit 1.36+ 호환성 패치 ─────────────────────────────
# <style> 블록은 원본 st.markdown으로 CSS 주입 (DOMPurify 우회),
# 그 외 HTML은 st.html()로 라우팅합니다.
_orig_markdown = st.markdown
def _md(body, unsafe_allow_html=False, **kw):
    if unsafe_allow_html:
        body_str = str(body)
        if "<style" in body_str:
            _orig_markdown(body, unsafe_allow_html=True, **kw)
        else:
            st.html(body_str)
    else:
        _orig_markdown(body, **kw)
st.markdown = _md  # type: ignore
# ────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="H-Safe Loop",
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────
# PREMIUM GLOBAL CSS
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap');

/* ═══════════════════════════════════════════════════
   ① 강제 다크 모드 — 시스템 라이트/다크 설정 무관하게
      배경·텍스트 색을 완전히 고정합니다.
═══════════════════════════════════════════════════ */
:root {
    color-scheme: dark !important;
    --background-color: #0F172A;
    --secondary-bg-color: #1E293B;
    --text-color: #F8FAFC;
    --accent: #00F5D4;
}
html, body {
    background-color: #0F172A !important;
    color: #F8FAFC !important;
}
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
section.main,
.main {
    background-color: #0F172A !important;
    color: #F8FAFC !important;
}
/* 모든 Streamlit 마크다운/텍스트 컨테이너 강제 흰색 */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span:not([style]),
[data-testid="stText"] p,
.stText p {
    color: #F8FAFC !important;
}
/* 툴바·헤더 배경 강제 */
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"] {
    background-color: #0F172A !important;
}

/* ── 기반 리셋 ───────────────────────────────────────────── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}
.main .block-container {
    padding: 0 1.6rem 3rem;
    max-width: 1020px;
}
.stApp {
    background: #0F172A;
    background-image:
        radial-gradient(circle at 20% 20%, rgba(0,245,212,0.12) 0%, transparent 55%),
        radial-gradient(circle at 80% 80%, rgba(56,189,248,0.08) 0%, transparent 55%);
}

/* ── 사이드바 숨기기 ─────────────────────────────────────── */
div[data-testid="stSidebar"] { display: none; }
section[data-testid="stSidebarContent"] { display: none; }

/* ── 히어로 배너 ─────────────────────────────────────────── */
.hero {
    position: relative;
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 55%, #0F1F35 100%);
    border-radius: 0 0 28px 28px;
    padding: 2rem 2rem 1.8rem;
    margin: 0 -1.6rem 1.8rem;
    overflow: hidden;
    border-bottom: 1px solid rgba(255,255,255,0.06);
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background-image:
        repeating-linear-gradient(0deg, transparent, transparent 39px, rgba(255,255,255,0.02) 39px, rgba(255,255,255,0.02) 40px),
        repeating-linear-gradient(90deg, transparent, transparent 39px, rgba(255,255,255,0.02) 39px, rgba(255,255,255,0.02) 40px);
    pointer-events: none;
}
.hero::after {
    content: '';
    position: absolute; right: -60px; top: -60px;
    width: 300px; height: 300px; border-radius: 50%;
    background: radial-gradient(circle, rgba(0,245,212,0.14) 0%, transparent 70%);
    pointer-events: none;
}
.hero-eyebrow {
    display: inline-flex; align-items: center; gap: 0.5rem;
    background: rgba(0,245,212,0.15);
    border: 1px solid rgba(0,245,212,0.35);
    border-radius: 20px; padding: 4px 14px;
    font-size: 0.72rem; font-weight: 700;
    color: #00F5D4; letter-spacing: 0.8px;
    text-transform: uppercase; margin-bottom: 0.85rem;
}
.hero-title {
    font-size: 2.5rem; font-weight: 900; color: #fff;
    letter-spacing: -1.5px; line-height: 1.05;
    margin: 0 0 0.35rem;
}
.hero-title span {
    background: linear-gradient(90deg, #00F5D4, #38BDF8);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    font-size: 0.86rem; color: rgba(255,255,255,0.48);
    font-weight: 500; margin: 0;
    max-width: 480px;
}

/* KPI 행 ── 4개 타일 */
.hero-kpi-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.75rem;
    margin-top: 1.6rem;
}
.hero-kpi {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 16px;
    padding: 1rem 1.1rem 0.9rem;
    position: relative; overflow: hidden;
    transition: border-color .2s, background .2s;
}
.hero-kpi:hover {
    background: rgba(255,255,255,0.08);
    border-color: rgba(255,255,255,0.15);
}
.hero-kpi::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: var(--kpi-c, linear-gradient(90deg, #00F5D4, transparent));
}
.hero-kpi-icon {
    font-size: 1.1rem; margin-bottom: 0.55rem; display: block; line-height: 1;
}
.hero-kpi-val {
    font-size: 1.45rem; font-weight: 900; color: #fff;
    letter-spacing: -0.5px; line-height: 1; display: block;
}
.hero-kpi-lbl {
    font-size: 0.65rem; color: rgba(255,255,255,0.42);
    font-weight: 600; margin-top: 0.3rem; display: block;
    letter-spacing: 0.4px;
}

/* 우측 상단 수상 뱃지 — 직사각형 리본 스타일 */
.hero-award {
    position: absolute; top: 1.4rem; right: 1.6rem;
    display: flex; flex-direction: column; align-items: center;
    gap: 0;
    z-index: 2;
}
.hero-award-seal {
    background: linear-gradient(145deg, #00F5D4, #0369A1);
    border-radius: 14px;
    padding: 10px 16px 8px;
    text-align: center;
    box-shadow:
        0 6px 20px rgba(0,245,212,0.5),
        inset 0 1px 0 rgba(255,255,255,0.2);
    border: 1px solid rgba(255,150,50,0.4);
    position: relative; overflow: hidden;
}
.hero-award-seal::before {
    content: '';
    position: absolute; inset: 0;
    background: repeating-linear-gradient(
        45deg, transparent, transparent 4px,
        rgba(255,255,255,0.04) 4px, rgba(255,255,255,0.04) 5px
    );
}
.hero-award-trophy { font-size: 1.4rem; display: block; line-height: 1; margin-bottom: 4px; }
.hero-award-line1  { font-size: 0.62rem; font-weight: 900; color: #fff;
                     letter-spacing: 0.5px; display: block; line-height: 1.2; }
.hero-award-line2  { font-size: 0.56rem; font-weight: 700; color: rgba(255,255,255,0.75);
                     letter-spacing: 0.3px; display: block; line-height: 1.3; }

/* ── 섹션 헤더 ────────────────────────────────────────────── */
.sec-head {
    display: flex; align-items: center; gap: 0.6rem;
    margin: 1.8rem 0 1rem;
}
.sec-head-icon {
    width: 32px; height: 32px;
    background: linear-gradient(135deg, rgba(0,245,212,0.15), rgba(0,245,212,0.05));
    border: 1px solid rgba(0,245,212,0.3);
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.9rem;
}
.sec-head-text {
    font-size: 0.98rem; font-weight: 800;
    color: #F0F4FF;
    letter-spacing: -0.3px;
}
.sec-head-line {
    flex: 1; height: 1px;
    background: linear-gradient(90deg, rgba(255,255,255,0.08), transparent);
}

/* ── 통계 카드 ────────────────────────────────────────────── */
.stat-card {
    background: rgba(255,255,255,0.04);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 1.4rem 1.5rem;
    position: relative; overflow: hidden;
    transition: transform .2s, border-color .2s, box-shadow .2s;
    height: 100%;
}
.stat-card:hover {
    transform: translateY(-3px);
    border-color: rgba(255,255,255,0.16);
    box-shadow: 0 12px 40px rgba(0,0,0,0.3);
}
.stat-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0;
    height: 3px;
    background: var(--c, linear-gradient(90deg, #0369A1, #3B82F6));
}
.stat-card-icon {
    font-size: 1.5rem; margin-bottom: 0.7rem;
    opacity: 0.9;
}
.stat-label {
    font-size: 0.68rem; color: rgba(255,255,255,0.4);
    font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.8px; margin-bottom: 0.4rem;
}
.stat-value {
    font-size: 2rem; font-weight: 900;
    color: #fff; line-height: 1;
    letter-spacing: -0.5px;
}
.stat-delta {
    display: inline-flex; align-items: center; gap: 0.25rem;
    margin-top: 0.5rem;
    font-size: 0.73rem; font-weight: 700;
    color: #4ADE80;
    background: rgba(74,222,128,0.1);
    border-radius: 20px; padding: 2px 9px;
}
.stat-delta-warn {
    color: #F97316;
    background: rgba(249,115,22,0.1);
}
.stat-bg-glow {
    position: absolute; right: -20px; bottom: -20px;
    font-size: 4.5rem; opacity: 0.04;
    pointer-events: none; user-select: none;
    transform: rotate(-10deg);
}

/* ── PPE 카드 ─────────────────────────────────────────────── */
.ppe-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.9rem;
    margin-bottom: 0.5rem;
}
.ppe-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 1.4rem 1rem 1.2rem;
    text-align: center;
    position: relative; overflow: hidden;
    transition: transform .22s, border-color .22s, box-shadow .22s;
}
.ppe-card:hover {
    transform: translateY(-5px);
    border-color: rgba(0,245,212,0.5);
    box-shadow: 0 16px 48px rgba(0,245,212,0.18);
}
.ppe-card::after {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(135deg, rgba(0,245,212,0.0), rgba(0,245,212,0.06));
    opacity: 0;
    transition: opacity .22s;
    pointer-events: none;
}
.ppe-card:hover::after { opacity: 1; }
.ppe-emoji-wrap {
    width: 64px; height: 64px;
    background: rgba(255,255,255,0.06);
    border-radius: 50%; margin: 0 auto 0.8rem;
    display: flex; align-items: center; justify-content: center;
    font-size: 2rem;
    border: 1px solid rgba(255,255,255,0.08);
}
.ppe-name  { font-size: 0.95rem; font-weight: 800; color: #F0F4FF; }
.ppe-sub   { font-size: 0.68rem; color: rgba(255,255,255,0.35); margin-top: 0.15rem; font-weight: 500; }
.ppe-period { font-size: 0.65rem; color: rgba(255,255,255,0.25); margin-top: 0.3rem; }
.ppe-status-dot {
    position: absolute; top: 12px; right: 12px;
    width: 8px; height: 8px; border-radius: 50%;
}
.dot-ok  { background: #4ADE80; box-shadow: 0 0 6px #4ADE80; }
.dot-warn{ background: #F97316; box-shadow: 0 0 6px #F97316; }
.dot-bad { background: #F87171; box-shadow: 0 0 6px #F87171; animation: blink 1.2s infinite; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.3} }

/* ── 배지 ─────────────────────────────────────────────────── */
.badge {
    display: inline-block;
    margin-top: 0.6rem;
    padding: 3px 11px; border-radius: 20px;
    font-size: 0.66rem; font-weight: 800;
    letter-spacing: 0.3px;
}
.badge-ok   { background: rgba(74,222,128,0.12); color: #4ADE80; border: 1px solid rgba(74,222,128,0.25); }
.badge-warn { background: rgba(249,115,22,0.12);  color: #F97316; border: 1px solid rgba(249,115,22,0.3); }
.badge-bad  { background: rgba(248,113,113,0.12); color: #F87171; border: 1px solid rgba(248,113,113,0.25); }

/* ── 빠른 이동 버튼 행 ────────────────────────────────────── */
.quick-row {
    display: flex; gap: 0.8rem;
    margin: 0.4rem 0 1.2rem;
}
.quick-btn {
    flex: 1;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 14px;
    padding: 1rem 1.2rem;
    display: flex; align-items: center; gap: 0.8rem;
    cursor: pointer;
    transition: all .2s;
    text-decoration: none;
}
.quick-btn:hover {
    background: rgba(0,245,212,0.08);
    border-color: rgba(0,245,212,0.4);
    transform: translateX(3px);
}
.quick-btn-icon { font-size: 1.5rem; }
.quick-btn-title { font-size: 0.88rem; font-weight: 700; color: #F0F4FF; }
.quick-btn-sub   { font-size: 0.7rem; color: rgba(255,255,255,0.35); margin-top: 0.1rem; }
.quick-btn-arr   { margin-left: auto; font-size: 1rem; color: rgba(255,255,255,0.25); }

/* ── 데이터테이블 커스텀 ──────────────────────────────────── */
div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; }
div[data-testid="stDataFrame"] > div { background: rgba(255,255,255,0.03) !important; border-radius: 14px; }

/* ── 서브페이지 컨테이너 ─────────────────────────────────── */
.page-header {
    background: linear-gradient(135deg, rgba(0,245,212,0.2), rgba(0,245,212,0.05));
    border: 1px solid rgba(0,245,212,0.3);
    border-radius: 18px;
    padding: 1.3rem 1.6rem;
    margin-bottom: 1.4rem;
    display: flex; align-items: center; gap: 1rem;
}
.page-header-emoji { font-size: 2rem; }
.page-header-title { font-size: 1.2rem; font-weight: 800; color: #F0F4FF; letter-spacing: -0.3px; }
.page-header-sub   { font-size: 0.75rem; color: rgba(255,255,255,0.35); margin-top: 0.2rem; }
.page-header-badge {
    margin-left: auto;
    background: rgba(0,245,212,0.15);
    border: 1px solid rgba(0,245,212,0.35);
    border-radius: 20px; padding: 5px 14px;
    font-size: 0.7rem; font-weight: 800;
    color: #00F5D4;
    white-space: nowrap;
}

/* ── AI 결과 박스 ─────────────────────────────────────────── */
.ai-box {
    border-radius: 16px; padding: 1.3rem 1.5rem;
    border: 1px solid rgba(255,255,255,0.08);
    margin-top: 1rem;
    position: relative; overflow: hidden;
}
.ai-box::before {
    content: '';
    position: absolute; left: 0; top: 0; bottom: 0;
    width: 4px;
    background: var(--ai-accent, #3B82F6);
}
.ai-box-bg { position: absolute; inset: 0; opacity: 0.08; }
.ai-box-ok   { background: rgba(74,222,128,0.06); --ai-accent: #4ADE80; }
.ai-box-warn { background: rgba(249,115,22,0.06);  --ai-accent: #F97316; }
.ai-box-bad  { background: rgba(248,113,113,0.06); --ai-accent: #F87171; }
.ai-grade {
    font-size: 1.2rem; font-weight: 900;
    color: #F0F4FF; margin-bottom: 0.6rem;
    display: flex; align-items: center; gap: 0.5rem;
}
.ai-conf {
    margin-left: auto;
    font-size: 0.72rem; font-weight: 700;
    color: rgba(255,255,255,0.4);
    background: rgba(255,255,255,0.06);
    border-radius: 20px; padding: 3px 10px;
}
.ai-detail {
    font-size: 0.84rem;
    color: rgba(255,255,255,0.6);
    line-height: 1.8;
}
.ai-detail strong { color: rgba(255,255,255,0.85); }

/* ── 에스크로 타임라인 ────────────────────────────────────── */
.tl-wrap { position: relative; padding-left: 2rem; }
.tl-wrap::before {
    content: '';
    position: absolute; left: 10px; top: 24px; bottom: 24px;
    width: 1px;
    background: linear-gradient(180deg, #00F5D4, rgba(255,255,255,0.05));
}
.tl-item {
    position: relative;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 1.1rem 1.3rem;
    margin-bottom: 0.7rem;
    transition: border-color .25s, background .25s;
}
.tl-active  {
    background: rgba(0,245,212,0.07);
    border-color: rgba(0,245,212,0.4);
    box-shadow: 0 4px 20px rgba(0,245,212,0.12);
}
.tl-done    {
    background: rgba(74,222,128,0.04);
    border-color: rgba(74,222,128,0.2);
}
.tl-pending { opacity: 0.38; }
.tl-dot {
    position: absolute; left: -1.55rem; top: 1.15rem;
    width: 20px; height: 20px; border-radius: 50%;
    background: rgba(255,255,255,0.08);
    border: 2px solid rgba(255,255,255,0.12);
    display: flex; align-items: center; justify-content: center;
    font-size: 0.7rem;
}
.tl-dot-active { background: #00F5D4; border-color: #00F5D4; box-shadow: 0 0 10px rgba(0,245,212,0.5); }
.tl-dot-done   { background: #4ADE80; border-color: #4ADE80; }
.tl-step-title { font-weight: 800; font-size: 0.92rem; color: #F0F4FF; }
.tl-step-sub   { font-size: 0.77rem; color: rgba(255,255,255,0.4); margin-top: 0.2rem; line-height: 1.5; }

/* ── 에스크로 진행바 ──────────────────────────────────────── */
.esc-progress-track {
    background: rgba(255,255,255,0.06);
    border-radius: 20px; height: 6px;
    margin: 0.5rem 0 0.4rem; overflow: hidden;
}
.esc-progress-fill {
    height: 100%; border-radius: 20px;
    transition: width .6s cubic-bezier(.4,0,.2,1);
}
.esc-step-labels {
    display: flex; justify-content: space-between;
    font-size: 0.68rem; font-weight: 700;
    color: rgba(255,255,255,0.25);
    margin-bottom: 1.6rem;
}

/* ── ESG 카드 ─────────────────────────────────────────────── */
.esg-card {
    background: rgba(74,222,128,0.06);
    border: 1px solid rgba(74,222,128,0.18);
    border-radius: 16px; padding: 1.3rem 1.2rem;
    text-align: center; position: relative; overflow: hidden;
}
.esg-val   { font-size: 2rem; font-weight: 900; color: #4ADE80; letter-spacing: -0.5px; }
.esg-label { font-size: 0.7rem; color: rgba(255,255,255,0.4); font-weight: 600; margin-top: 0.3rem; text-transform: uppercase; letter-spacing: 0.5px; }
.esg-icon  { font-size: 0.95rem; margin-bottom: 0.4rem; }

/* ── 뒤로가기 버튼 ────────────────────────────────────────── */
.back-link {
    display: inline-flex; align-items: center; gap: 0.4rem;
    color: rgba(255,255,255,0.35);
    font-size: 0.78rem; font-weight: 600;
    margin-bottom: 1rem;
    cursor: pointer;
    padding: 5px 12px 5px 8px;
    border-radius: 8px;
    border: 1px solid rgba(255,255,255,0.08);
    background: rgba(255,255,255,0.03);
    transition: all .15s;
}
.back-link:hover { color: #F0F4FF; border-color: rgba(255,255,255,0.2); background: rgba(255,255,255,0.06); }

/* ── Streamlit 오버라이드 ──────────────────────────────────── */
.stButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.85rem !important;
    transition: all .18s !important;
    border: none !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #00F5D4, #38BDF8) !important;
    color: #0F172A !important;
    font-weight: 900 !important;
    box-shadow: 0 4px 16px rgba(0,245,212,0.30) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(0,245,212,0.45) !important;
}
.stButton > button:not([kind="primary"]) {
    background: rgba(255,255,255,0.06) !important;
    color: rgba(255,255,255,0.75) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
}
.stButton > button:not([kind="primary"]):hover {
    background: rgba(255,255,255,0.10) !important;
    color: #fff !important;
    transform: translateY(-1px) !important;
}

/* ══════════════════════════════════════════════════
   네이티브 위젯 다크 테마 (Streamlit 1.40+ 호환)
   모든 선택자를 data-testid 기반으로 통일
══════════════════════════════════════════════════ */

/* 모든 위젯 라벨 텍스트 흰색 강제 */
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] label p,
div[data-testid="stWidgetLabel"] p,
div[data-testid="stWidgetLabel"] span,
label[data-testid="stWidgetLabel"],
label[data-testid="stWidgetLabel"] p {
    color: rgba(255,255,255,0.75) !important;
    font-weight: 600 !important;
}

/* 텍스트 / 숫자 입력 */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input,
.stTextInput input,
.stNumberInput input {
    background: rgba(255,255,255,0.07) !important;
    border-color: rgba(255,255,255,0.15) !important;
    color: #F0F4FF !important;
    border-radius: 10px !important;
}
div[data-testid="stTextInput"] input::placeholder,
div[data-testid="stNumberInput"] input::placeholder {
    color: rgba(255,255,255,0.3) !important;
}

/* 날짜 입력 */
div[data-testid="stDateInput"] input,
div[data-testid="stDateInput"] div[data-baseweb="input"],
.stDateInput input {
    background: rgba(255,255,255,0.07) !important;
    border-color: rgba(255,255,255,0.15) !important;
    color: #F0F4FF !important;
    border-radius: 10px !important;
}
div[data-testid="stDateInput"] svg { fill: rgba(255,255,255,0.5) !important; }

/* 셀렉트박스 */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
div[data-testid="stSelectbox"] div[data-baseweb="select"],
.stSelectbox div[data-baseweb="select"] {
    background: rgba(255,255,255,0.07) !important;
    border-color: rgba(255,255,255,0.15) !important;
    color: #F0F4FF !important;
    border-radius: 10px !important;
}
div[data-testid="stSelectbox"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stSelectbox"] span { color: #F0F4FF !important; }

/* 체크박스 — 라벨 텍스트 */
div[data-testid="stCheckbox"] label span,
div[data-testid="stCheckbox"] label p,
div[data-testid="stCheckbox"] p,
.stCheckbox label span {
    color: rgba(255,255,255,0.82) !important;
    font-size: 0.84rem !important;
}

/* 슬라이더 */
div[data-testid="stSlider"] { padding: 0.5rem 0; }
div[data-testid="stSlider"] label,
div[data-testid="stSlider"] label p { color: rgba(255,255,255,0.75) !important; }

/* 파일 업로더 */
div[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.03) !important;
    border-color: rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
}
div[data-testid="stFileUploader"] label,
div[data-testid="stFileUploader"] label p { color: rgba(255,255,255,0.65) !important; }
div[data-testid="stFileUploader"] span   { color: rgba(255,255,255,0.45) !important; }

/* 캡션 */
div[data-testid="stCaptionContainer"] p,
.stCaption { color: rgba(255,255,255,0.38) !important; }

/* 메트릭 타일 */
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.04);
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.07);
    padding: 0.8rem 1rem;
}
div[data-testid="metric-container"] label,
div[data-testid="metric-container"] label p {
    color: rgba(255,255,255,0.45) !important;
    font-weight: 600 !important;
}
div[data-testid="metric-container"] [data-testid="stMetricValue"],
div[data-testid="metric-container"] [data-testid="stMetricValue"] div {
    color: #F0F4FF !important;
    font-weight: 800 !important;
}

/* 데이터프레임 */
div[data-testid="stDataFrame"] thead th { background: rgba(0,245,212,0.25) !important; color: #93B9E6 !important; }

/* 알림 박스 */
div[data-testid="stAlert"] { border-radius: 12px !important; }
div[data-testid="stInfo"]    { background: rgba(59,130,246,0.08) !important; border-color: rgba(59,130,246,0.25) !important; }
div[data-testid="stSuccess"] { background: rgba(74,222,128,0.07) !important; border-color: rgba(74,222,128,0.25) !important; }
div[data-testid="stWarning"] { background: rgba(249,115,22,0.08) !important;  border-color: rgba(249,115,22,0.3) !important; }
div[data-testid="stError"]   { background: rgba(248,113,113,0.08) !important; border-color: rgba(248,113,113,0.25) !important; }
div[data-testid="stInfo"] p, div[data-testid="stSuccess"] p,
div[data-testid="stWarning"] p, div[data-testid="stError"] p { color: rgba(255,255,255,0.85) !important; }

/* 일반 텍스트 / 마크다운 */
div[data-testid="stMarkdownContainer"] p { color: rgba(255,255,255,0.8) !important; }
.stSlider { padding: 0.5rem 0; }

/* ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   카카오 알림톡 시뮬레이터 전용 CSS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ */

/* ── 데모 단계 버튼 그룹 ──────────────────────────── */
.demo-stage-row {
    display: flex; gap: 0.6rem;
    flex-wrap: wrap; margin: 0.8rem 0 1.2rem;
}
.demo-stage-btn {
    flex: 1; min-width: 90px;
    padding: 0.7rem 0.5rem;
    border-radius: 12px;
    text-align: center;
    cursor: pointer;
    border: 1.5px solid rgba(255,255,255,0.08);
    background: rgba(255,255,255,0.04);
    transition: all .18s;
    user-select: none;
}
.demo-stage-btn:hover { transform: translateY(-2px); }
.demo-stage-btn .ds-icon { font-size: 1.3rem; display: block; margin-bottom: 0.2rem; }
.demo-stage-btn .ds-days { font-size: 1rem; font-weight: 900; display: block; }
.demo-stage-btn .ds-lbl  { font-size: 0.62rem; font-weight: 600; opacity: 0.6;
                            text-transform: uppercase; letter-spacing: 0.5px; display: block; }
.ds-safe  { border-color: rgba(74,222,128,0.3);  color: #4ADE80;  background: rgba(74,222,128,0.06); }
.ds-warn  { border-color: rgba(251,191,36,0.4);  color: #FBBF24;  background: rgba(251,191,36,0.07); }
.ds-alert { border-color: rgba(249,115,22,0.4);   color: #F97316;  background: rgba(249,115,22,0.07); }
.ds-crit  { border-color: rgba(248,113,113,0.4); color: #F87171;  background: rgba(248,113,113,0.07);
            animation: blink-border 1.4s infinite; }
.ds-active { box-shadow: 0 0 0 2px currentColor; opacity: 1 !important; transform: translateY(-3px) !important; }
@keyframes blink-border { 0%,100%{opacity:1} 50%{opacity:0.55} }

/* ── 스마트폰 프레임 ──────────────────────────────── */
.phone-shell {
    max-width: 360px;
    margin: 0 auto;
    background: #1C1C1E;
    border-radius: 40px;
    padding: 18px 12px 24px;
    box-shadow:
        0 0 0 1px rgba(255,255,255,0.1),
        0 30px 80px rgba(0,0,0,0.7),
        inset 0 1px 0 rgba(255,255,255,0.08);
    position: relative;
}
.phone-notch {
    width: 90px; height: 26px;
    background: #1C1C1E;
    border-radius: 0 0 16px 16px;
    margin: 0 auto 10px;
    display: flex; align-items: center; justify-content: center;
    position: relative;
}
.phone-notch::before {
    content: '';
    width: 10px; height: 10px; border-radius: 50%;
    background: #2C2C2E;
    box-shadow: inset 0 0 4px rgba(0,0,0,0.5);
}
.phone-screen {
    background: #F2F1F6;
    border-radius: 26px;
    overflow: hidden;
    min-height: 480px;
}
.phone-statusbar {
    background: #F2F1F6;
    padding: 8px 18px 4px;
    display: flex; justify-content: space-between; align-items: center;
}
.phone-statusbar-time {
    font-size: 0.78rem; font-weight: 800;
    color: #000; letter-spacing: -0.3px;
}
.phone-statusbar-icons {
    font-size: 0.65rem; color: #000; letter-spacing: 0.5px;
}
.phone-appbar {
    background: #F2F1F6;
    padding: 4px 14px 10px;
    font-size: 0.7rem; font-weight: 700;
    color: #8E8E93;
    border-bottom: 0.5px solid #D1D1D6;
    text-align: center;
    letter-spacing: 0.2px;
}

/* ── 알림 없음 상태 ──────────────────────────────── */
.phone-empty {
    padding: 60px 20px;
    text-align: center;
    color: #8E8E93;
    font-size: 0.82rem;
}
.phone-empty-icon { font-size: 2.5rem; display: block; margin-bottom: 0.6rem; opacity: 0.5; }

/* ── 카카오 알림톡 카드 ───────────────────────────── */
.kakao-card {
    margin: 10px 10px;
    background: #fff;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 2px 12px rgba(0,0,0,0.12);
    animation: slideIn .35s cubic-bezier(.4,0,.2,1);
}
@keyframes slideIn {
    from { opacity:0; transform: translateY(-10px) scale(.97); }
    to   { opacity:1; transform: translateY(0)    scale(1); }
}
.kakao-header {
    background: #FEE500;
    padding: 10px 14px;
    display: flex; align-items: center; gap: 8px;
}
.kakao-k-logo {
    width: 28px; height: 28px;
    background: #3C1E1E;
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.8rem; font-weight: 900; color: #FEE500;
    flex-shrink: 0;
    letter-spacing: -1px;
}
.kakao-header-text {
    flex: 1;
}
.kakao-brand {
    font-size: 0.72rem; font-weight: 800;
    color: #000; line-height: 1;
}
.kakao-verified {
    font-size: 0.62rem; color: #555; font-weight: 500;
    display: flex; align-items: center; gap: 3px; margin-top: 1px;
}
.kakao-time {
    font-size: 0.6rem; color: #999; font-weight: 600;
    white-space: nowrap;
}
.kakao-body {
    padding: 14px 14px 12px;
}
.kakao-alert-label {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 0.62rem; font-weight: 800;
    margin-bottom: 8px;
    letter-spacing: 0.3px;
}
.kl-warn  { background: #FFF3CD; color: #856404; }
.kl-alert { background: #FFE5D0; color: #CC4A00; }
.kl-crit  { background: #FFDDDD; color: #CC0000; }
.kakao-msg-title {
    font-size: 0.82rem; font-weight: 800;
    color: #000; line-height: 1.4;
    margin-bottom: 8px;
}
.kakao-msg-body {
    font-size: 0.77rem; color: #333;
    line-height: 1.65;
    border-top: 0.5px solid #F0F0F0;
    padding-top: 9px;
    margin-top: 2px;
}
.kakao-msg-body b { color: #000; }
.kakao-divider {
    height: 0.5px; background: #F0F0F0;
    margin: 10px 0;
}
.kakao-btn-area {
    display: flex; flex-direction: column; gap: 6px;
}
.kakao-btn-primary {
    background: #FEE500;
    border-radius: 8px;
    padding: 10px;
    text-align: center;
    font-size: 0.75rem; font-weight: 800;
    color: #000;
    cursor: pointer;
}
.kakao-btn-secondary {
    background: #F5F5F5;
    border-radius: 8px;
    padding: 8px;
    text-align: center;
    font-size: 0.72rem; font-weight: 700;
    color: #555;
    cursor: pointer;
}
.kakao-footer {
    padding: 8px 14px 12px;
    font-size: 0.6rem; color: #AEAEB2;
    border-top: 0.5px solid #F0F0F0;
    line-height: 1.5;
}

/* ── 알림 이력 타임라인 ───────────────────────────── */
.hist-wrap { margin-top: 0.5rem; }
.hist-item {
    display: flex; gap: 1rem; align-items: flex-start;
    padding: 0.9rem 1.1rem;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    margin-bottom: 0.5rem;
    position: relative;
    transition: border-color .2s;
}
.hist-item:hover { border-color: rgba(255,255,255,0.14); }
.hist-icon-wrap {
    width: 36px; height: 36px;
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem; flex-shrink: 0;
}
.hi-safe  { background: rgba(74,222,128,0.12);   border: 1px solid rgba(74,222,128,0.25); }
.hi-warn  { background: rgba(251,191,36,0.12);   border: 1px solid rgba(251,191,36,0.25); }
.hi-alert { background: rgba(249,115,22,0.12);    border: 1px solid rgba(249,115,22,0.25); }
.hi-crit  { background: rgba(248,113,113,0.12);  border: 1px solid rgba(248,113,113,0.25); }
.hist-content { flex: 1; min-width: 0; }
.hist-row1 {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 0.2rem;
}
.hist-name   { font-size: 0.84rem; font-weight: 800; color: #F0F4FF; }
.hist-time   { font-size: 0.65rem; color: rgba(255,255,255,0.3); font-weight: 600; }
.hist-stage  { font-size: 0.72rem; font-weight: 700; }
.hs-safe  { color: #4ADE80; }
.hs-warn  { color: #FBBF24; }
.hs-alert { color: #F97316; }
.hs-crit  { color: #F87171; }
.hist-msg { font-size: 0.75rem; color: rgba(255,255,255,0.4); margin-top: 0.15rem;
            white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.hist-read-badge {
    flex-shrink: 0;
    font-size: 0.6rem; font-weight: 700;
    padding: 2px 8px; border-radius: 20px;
    margin-left: 0.5rem;
    align-self: center;
}
.hb-read { background: rgba(74,222,128,0.1); color: #4ADE80; border: 1px solid rgba(74,222,128,0.2); }
.hb-sent { background: rgba(255,255,255,0.06); color: rgba(255,255,255,0.35); border: 1px solid rgba(255,255,255,0.08); }

/* ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   사업장 선택 스플래시 페이지 — 풀스크린 오버레이
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ */

/* Streamlit 크롬 숨기기 (스플래시 전용) */
body.splash-active header[data-testid="stHeader"],
body.splash-active footer,
body.splash-active [data-testid="stToolbar"],
body.splash-active [data-testid="stDecoration"] {
    display: none !important;
}

/* 풀스크린 오버레이 */
.splash-overlay {
    position: fixed;
    top: 0; left: 0;
    width: 100vw; height: 100vh;
    z-index: 99999;
    display: flex; align-items: center; justify-content: center;
    overflow: hidden;
    background: #060D19;
}

/* 배경 그라데이션 애니메이션 orbs */
.splash-bg {
    position: absolute; inset: 0;
    overflow: hidden;
    pointer-events: none;
}
.splash-orb {
    position: absolute;
    border-radius: 50%;
    filter: blur(80px);
    opacity: 0.55;
    animation: orb-float 8s ease-in-out infinite;
}
.splash-orb-1 {
    width: 520px; height: 520px;
    background: radial-gradient(circle, #00F5D4 0%, transparent 70%);
    top: -140px; left: -120px;
    animation-delay: 0s;
}
.splash-orb-2 {
    width: 480px; height: 480px;
    background: radial-gradient(circle, #0369A1 0%, transparent 70%);
    bottom: -100px; right: -80px;
    animation-delay: -3s;
}
.splash-orb-3 {
    width: 320px; height: 320px;
    background: radial-gradient(circle, #7C3AED 0%, transparent 70%);
    top: 50%; right: 15%;
    opacity: 0.35;
    animation-delay: -5.5s;
}
@keyframes orb-float {
    0%, 100% { transform: translate(0, 0) scale(1); }
    33%       { transform: translate(30px, -40px) scale(1.07); }
    66%       { transform: translate(-20px, 25px) scale(0.95); }
}

/* 격자 오버레이 */
.splash-grid {
    position: absolute; inset: 0;
    background-image:
        linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
    background-size: 48px 48px;
    mask-image: radial-gradient(ellipse 80% 80% at 50% 50%, black 40%, transparent 100%);
}

/* 중앙 콘텐츠 카드 */
.splash-center {
    position: relative; z-index: 2;
    width: 100%; max-width: 440px;
    padding: 0 1.5rem;
    text-align: center;
    animation: splash-fadein 0.8s cubic-bezier(0.16,1,0.3,1) both;
}
@keyframes splash-fadein {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* 로고 링 */
.splash-logo-ring {
    width: 88px; height: 88px;
    border-radius: 50%;
    background: conic-gradient(from 0deg, #00F5D4 0%, #38BDF8 30%, #0369A1 60%, #00F5D4 100%);
    padding: 2px;
    margin: 0 auto 1.6rem;
    box-shadow: 0 0 60px rgba(0,245,212,0.4), 0 0 120px rgba(0,245,212,0.15);
    animation: ring-spin 6s linear infinite;
}
.splash-logo-inner {
    width: 100%; height: 100%;
    border-radius: 50%;
    background: #060D19;
    display: flex; align-items: center; justify-content: center;
    font-size: 2.6rem;
}
@keyframes ring-spin {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}

/* 배지 */
.splash-badge {
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(0,245,212,0.1);
    border: 1px solid rgba(0,245,212,0.3);
    border-radius: 20px; padding: 5px 16px;
    font-size: 0.68rem; font-weight: 800;
    color: #38BDF8; letter-spacing: 1px;
    text-transform: uppercase; margin-bottom: 1.1rem;
}
.splash-badge::before { content: '✦'; opacity: 0.7; }

/* 타이틀 */
.splash-title {
    font-size: clamp(2rem, 6vw, 3rem);
    font-weight: 900; color: #fff;
    letter-spacing: -2px; line-height: 1.0;
    margin: 0 0 0.25rem;
}
.splash-title-sub {
    font-size: clamp(1.1rem, 3.5vw, 1.55rem);
    font-weight: 900;
    background: linear-gradient(90deg, #00F5D4, #00F5D4, #00F5D4);
    background-size: 200% auto;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 3s linear infinite;
    letter-spacing: -0.5px;
}
@keyframes shimmer {
    from { background-position: 0% center; }
    to   { background-position: 200% center; }
}

/* 서브타이틀 */
.splash-desc {
    font-size: 0.8rem; color: rgba(255,255,255,0.38);
    line-height: 1.65; margin: 0.8rem 0 2rem;
    font-weight: 500;
}
.splash-desc b { color: rgba(255,255,255,0.6); font-weight: 700; }

/* 입력창 래퍼 */
.splash-input-label {
    font-size: 0.7rem; font-weight: 700;
    color: rgba(255,255,255,0.4);
    text-transform: uppercase; letter-spacing: 0.8px;
    margin-bottom: 0.5rem; text-align: left;
}
.splash-divider {
    display: flex; align-items: center; gap: 0.8rem;
    margin: 0.5rem 0;
    font-size: 0.65rem; color: rgba(255,255,255,0.25);
}
.splash-divider::before, .splash-divider::after {
    content: ''; flex: 1;
    height: 1px; background: rgba(255,255,255,0.08);
}
.splash-footer-note {
    margin-top: 1.8rem;
    font-size: 0.62rem; color: rgba(255,255,255,0.2);
    letter-spacing: 0.3px;
}

/* ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   보호구 종류 선택 페이지
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ */
.subtype-group-label {
    font-size: 0.72rem; font-weight: 800;
    text-transform: uppercase; letter-spacing: 0.6px;
    padding: 0.35rem 0.9rem;
    border-radius: 8px;
    display: inline-block;
    margin: 1.1rem 0 0.6rem;
    background: rgba(255,255,255,0.06);
    color: rgba(255,255,255,0.55);
    border: 1px solid rgba(255,255,255,0.08);
}
.subtype-card {
    background: rgba(255,255,255,0.04);
    border: 1.5px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 1.2rem 1.3rem;
    transition: all .2s; cursor: pointer;
    height: 100%; position: relative; overflow: hidden;
}
.subtype-card:hover {
    border-color: var(--stc, rgba(0,245,212,0.5));
    background: rgba(255,255,255,0.07);
    transform: translateY(-3px);
    box-shadow: 0 12px 32px rgba(0,0,0,0.25);
}
.subtype-tag {
    font-size: 0.6rem; font-weight: 800;
    padding: 2px 9px; border-radius: 20px;
    background: rgba(0,245,212,0.12);
    color: #00F5D4;
    border: 1px solid rgba(0,245,212,0.25);
    letter-spacing: 0.4px;
    text-transform: uppercase;
    display: inline-block; margin-bottom: 0.6rem;
}
.subtype-name {
    font-size: 1.05rem; font-weight: 900;
    color: #F0F4FF; margin-bottom: 0.4rem;
    letter-spacing: -0.3px;
}
.subtype-desc {
    font-size: 0.75rem; color: rgba(255,255,255,0.45);
    line-height: 1.55; white-space: pre-line;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# Session State 초기화
# ─────────────────────────────────────────────────────────────
DEFAULTS = {
    "page":               "home",
    "workplace_selected": False,
    "workplace_name":     "",
    "ppe_subtype":        {"helmet": None, "shoes": None, "harness": None, "mask": None},
    "escrow_step":        0,
    "ai_done":            False,
    "ai_grade":           None,
    "ai_ppe":             "",
    "ai_reason":          "",
    "esg_done":           False,
    "total_replaced":     4,
    "total_recycled":     3.2,
    "total_co2":          2.0,
    "purchase_dates": {
        "helmet":  date.today() - timedelta(days=120),
        "shoes":   date.today() - timedelta(days=200),
        "harness": date.today() - timedelta(days=300),
    },
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─────────────────────────────────────────────────────────────
# PPE 메타데이터
# ─────────────────────────────────────────────────────────────
PPE_META = {
    "helmet": {
        "emoji":"⛑️","name":"안전모","sub":"Hard Hat","days":730,"label":"2년",
        "color":"#00F5D4",
        "defects":["충격 이력 발생","재질 열화 (백화 현상)","변색",
                   "착장제 손상 (라이너/끈)","턱끈 기능 상실","고온 열변형"],
    },
    "shoes": {
        "emoji":"👟","name":"안전화","sub":"Safety Shoes","days":180,"label":"6개월",
        "color":"#3B82F6",
        "defects":["밑창 마모 (2mm 이하)","가수분해 (중창 균열/가루)",
                   "심금 손상 (철심 노출)","창 분리 (입벌림)",
                   "화학적 변형","오염물 침착"],
    },
    "harness": {
        "emoji":"🔗","name":"안전대","sub":"Safety Harness","days":730,"label":"2년",
        "color":"#A78BFA",
        "defects":["성능 저하 (추락 충격)","노후화 (제조 3년 경과)",
                   "웨빙 마모/절단","버클 잠금 불량","D링 변형/부식","봉제 풀림"],
    },
    "mask": {
        "emoji":"🎭","name":"방독마스크","sub":"Gas Mask / Filter","days":None,"label":"파과시간",
        "color":"#34D399",
        "defects":["사용 시간 초과 (파과)","육안상 오염/변색","흡기 저항 증가","밀착 불량"],
    },
}

# ─────────────────────────────────────────────────────────────
# 보호구 세부 종류 메타데이터
# ─────────────────────────────────────────────────────────────
PPE_SUBTYPES: dict = {
    "helmet": [
        {"key":"A",   "name":"A형",   "tag":"기본",
         "desc":"낙하·비래 물체에 의한 충격 위험 방호\n일반 건설·제조 현장에서 가장 많이 사용"},
        {"key":"AB",  "name":"AB형",  "tag":"추락",
         "desc":"A형 기능 + 추락에 의한 위험 방호\n고소 작업(2m 이상) 작업자에게 필수"},
        {"key":"AE",  "name":"AE형",  "tag":"전기",
         "desc":"A형 기능 + 전기 위험 방호 (내전압 7,000V)\n전기 설비·전선 인접 작업에 적합"},
        {"key":"ABE", "name":"ABE형", "tag":"통합",
         "desc":"낙하·비래 + 추락 + 전기 위험 통합 방호\n가장 높은 수준의 보호 성능 (고압 고소 현장)"},
    ],
    "shoes": [
        {"key":"light",  "name":"경작업용",   "tag":"경량",
         "desc":"발끝 부위(toe cap) 보호 위주\n창고·물류·경공업 등 경량 작업에 적합"},
        {"key":"normal", "name":"보통작업용",  "tag":"일반",
         "desc":"발가락 + 발등 보호 (중간 수준 압박 저항)\n일반 건설 현장·설비 관리 작업에 최적"},
        {"key":"heavy",  "name":"중작업용",   "tag":"중공업",
         "desc":"발가락·발등 + 중량물 낙하 방호 (고압축 강도)\n철강·조선·플랜트 등 중공업 현장 필수"},
    ],
    "harness": [
        {
            "group": "벨트식 안전대",
            "color": "#A78BFA",
            "items": [
                {"key":"belt_1", "name":"1개걸이용",
                 "desc":"단일 고리로 구조물에 연결\n간단한 고소 작업 시 사용"},
                {"key":"belt_u", "name":"U자걸이용",
                 "desc":"U자 형태로 기둥·파이프에 걸어 사용\n수평 이동 작업에 적합"},
            ],
        },
        {
            "group": "그네식 안전대",
            "color": "#818CF8",
            "items": [
                {"key":"harness_1", "name":"1개걸이용",
                 "desc":"전신 지지 방식으로 추락 저지 성능 우수\n고층·타워크레인 등 고위험 현장"},
                {"key":"harness_u", "name":"U자걸이용",
                 "desc":"그네식 하네스 + U자 연결 방식\n안전 로프로 넓은 범위 이동 가능"},
            ],
        },
    ],
    "mask": [
        {
            "group": "격리식",
            "color": "#34D399",
            "items": [
                {"key":"iso_full", "name":"전면형",
                 "desc":"얼굴 전체 밀폐, 눈·코·입 동시 보호\n고농도 유해물질 작업에 사용"},
                {"key":"iso_half", "name":"반면형",
                 "desc":"코·입 부위만 보호 (눈 별도 보호 필요)\n저농도~중농도 유해 가스 환경"},
            ],
        },
        {
            "group": "직결식",
            "color": "#6EE7B7",
            "items": [
                {"key":"dir_full1", "name":"전면형 (1안식)",
                 "desc":"렌즈 1개, 전면 밀착형 (소형·경량)\n화학·도료 작업 현장"},
                {"key":"dir_full2", "name":"전면형 (2안식)",
                 "desc":"렌즈 2개, 더 넓은 시야각 확보\n세밀한 작업·고정밀 공정"},
                {"key":"dir_half",  "name":"반면형",
                 "desc":"직결식 소형 반면 마스크\n일반 유기용제·분진 혼재 작업"},
            ],
        },
    ],
}

# ─────────────────────────────────────────────────────────────
# 유틸리티
# ─────────────────────────────────────────────────────────────
def nav(page: str):
    st.session_state.page = page
    st.rerun()


def ppe_status(key: str):
    m = PPE_META[key]
    if m["days"] is None:
        return "확인필요", "badge-warn", "dot-warn"
    pd_ = st.session_state.purchase_dates.get(key, date.today() - timedelta(days=30))
    left = (pd_ + timedelta(days=m["days"]) - date.today()).days
    if left > 30:  return "정상", "badge-ok", "dot-ok"
    if left > 0:   return f"D-{left}", "badge-warn", "dot-warn"
    return "교체필요", "badge-bad", "dot-bad"


def gauge(used: float, total: float, title: str, accent: str) -> go.Figure:
    pct = min(used / total * 100, 100) if total > 0 else 100
    bar_c = "#4ADE80" if pct < 55 else ("#F97316" if pct < 85 else "#F87171")
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=round(pct, 1),
        number={"suffix":"%","font":{"size":28,"color":accent,"family":"Inter"}},
        title={"text":title,"font":{"size":11,"color":"rgba(255,255,255,0.4)","family":"Inter"}},
        gauge={
            "axis":{"range":[0,100],"tickwidth":0,"tickcolor":"rgba(255,255,255,0.1)",
                    "tickfont":{"size":9,"color":"rgba(255,255,255,0.3)"}},
            "bar":{"color":bar_c,"thickness":0.3},
            "bgcolor":"rgba(255,255,255,0.03)","borderwidth":0,
            "steps":[
                {"range":[0,55], "color":"rgba(74,222,128,0.08)"},
                {"range":[55,85],"color":"rgba(249,115,22,0.08)"},
                {"range":[85,100],"color":"rgba(248,113,113,0.08)"},
            ],
            "threshold":{"line":{"color":"#F87171","width":2},
                         "thickness":0.85,"value":100},
        },
    ))
    fig.update_layout(
        height=220,
        margin=dict(t=50,b=10,l=20,r=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def donut(used: float, total: float, accent: str) -> go.Figure:
    rem = max(total - used, 0)
    pct = min(used/total*100, 100) if total > 0 else 100
    c = "#4ADE80" if pct < 55 else ("#F97316" if pct < 85 else "#F87171")
    fig = go.Figure(go.Pie(
        values=[min(used,total), rem],
        labels=["경과","잔여"],
        hole=0.70,
        marker=dict(colors=[c,"rgba(255,255,255,0.05)"],
                    line=dict(color="rgba(0,0,0,0)",width=0)),
        textinfo="none",
        hovertemplate="%{label}: %{value:.0f}일<extra></extra>",
    ))
    fig.update_layout(
        annotations=[dict(
            text=f"<b>{int(rem)}</b><br><span style='font-size:10px;color:rgba(255,255,255,0.4)'>일 남음</span>",
            font=dict(size=16, color="#fff", family="Inter"),
            showarrow=False,
        )],
        showlegend=False, height=200,
        margin=dict(t=10,b=10,l=10,r=10),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    return fig


# ─────────────────────────────────────────────────────────────
# 공통 섹션 헤더
# ─────────────────────────────────────────────────────────────
def sec(icon: str, text: str):
    st.markdown(f"""
    <div class="sec-head">
        <div class="sec-head-icon">{icon}</div>
        <span class="sec-head-text">{text}</span>
        <div class="sec-head-line"></div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# PPE 진단 공통 페이지
# ─────────────────────────────────────────────────────────────
def render_ppe_detail(key: str):
    m = PPE_META[key]
    today = date.today()
    purchase = st.session_state.purchase_dates.get(key, today - timedelta(days=60))
    replace_dt = purchase + timedelta(days=m["days"])
    days_used  = (today - purchase).days
    days_left  = (replace_dt - today).days

    # 상단
    status_lbl = "정상" if days_left > 30 else (f"D-{days_left}" if days_left > 0 else "교체필요")
    st.markdown(f"""
    <div class="page-header">
        <div class="page-header-emoji">{m['emoji']}</div>
        <div>
            <div class="page-header-title">{m['name']} 정밀 진단</div>
            <div class="page-header-sub">{m['sub']} · 법정 교체주기 {m['label']}</div>
        </div>
        <div class="page-header-badge">{status_lbl}</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("← 홈으로", key="back_btn"):
        nav("home")

    sec("⏱️", "수명 현황")
    col_gauge, col_donut, col_info = st.columns([1.1, 0.9, 1])
    with col_gauge:
        st.plotly_chart(gauge(days_used, m["days"], "수명 소진률", m["color"]),
                        use_container_width=True, config={"displayModeBar": False})
    with col_donut:
        st.plotly_chart(donut(days_used, m["days"], m["color"]),
                        use_container_width=True, config={"displayModeBar": False})
    with col_info:
        st.markdown("<br>", unsafe_allow_html=True)
        new_date = st.date_input("📅 구매(지급)일", value=purchase,
                                  min_value=date(2020, 1, 1),
                                  max_value=date(2030, 12, 31),
                                  key=f"date_{key}")
        if new_date != purchase:
            st.session_state.purchase_dates[key] = new_date
            st.rerun()
        bg = "rgba(74,222,128,0.08)" if days_left>30 else ("rgba(249,115,22,0.08)" if days_left>0 else "rgba(248,113,113,0.08)")
        bc = "#4ADE80" if days_left>30 else ("#F97316" if days_left>0 else "#F87171")
        st.markdown(f"""
        <div style="background:{bg};border:1px solid {bc}30;border-radius:14px;
                    padding:1rem 1.1rem;margin-top:0.8rem;">
            <div style="font-size:0.68rem;color:rgba(255,255,255,0.4);
                        font-weight:700;text-transform:uppercase;letter-spacing:0.6px;">
                교체 예정일
            </div>
            <div style="font-size:1.2rem;font-weight:900;color:{bc};margin:0.25rem 0;">
                {replace_dt.strftime('%Y.%m.%d')}
            </div>
            <div style="font-size:0.76rem;color:rgba(255,255,255,0.4);">
                {f'잔여 {days_left}일' if days_left > 0 else f'⚠ {abs(days_left)}일 초과'}
            </div>
        </div>
        """, unsafe_allow_html=True)

    if days_left > 30:
        st.success(f"✅ 정상 상태 — 교체까지 **{days_left}일** 남았습니다.")
    elif days_left > 0:
        st.warning(f"⚠️ 교체 임박 — **{days_left}일** 후 수명 만료됩니다.")
    else:
        st.error(f"🔴 즉시 교체 필요 — 수명이 **{abs(days_left)}일** 초과되었습니다!")

    sec("🤖", "AI Vision 정밀 진단")
    col_upload, col_defect = st.columns([1, 1])

    with col_upload:
        photo = st.file_uploader("보호구 상태 사진 업로드 (JPG · PNG)",
                                  type=["jpg","jpeg","png","webp"], key=f"photo_{key}")
        if photo:
            st.image(photo, caption="업로드된 사진", use_container_width=True)

    with col_defect:
        st.markdown("<span style='color:rgba(255,255,255,0.6);font-size:0.84rem;font-weight:600;'>🔎 결함 항목 선택 (복수 가능)</span>", unsafe_allow_html=True)
        selected_defects = []
        d_cols = st.columns(2)
        for i, d in enumerate(m["defects"]):
            with d_cols[i % 2]:
                if st.checkbox(d, key=f"defect_{key}_{i}"):
                    selected_defects.append(d)
        custom = st.text_input("✍️ 기타 결함", placeholder="직접 입력...", key=f"custom_{key}")
        if custom:
            selected_defects.append(custom)

    run_btn = st.button("🤖 AI 진단 실행", type="primary",
                         use_container_width=True, key=f"run_{key}",
                         disabled=(photo is None))
    if run_btn and photo:
        prog = st.progress(0)
        msgs = [
            "🔍 이미지 전처리 중...",
            "🧠 AI 딥러닝 모델 추론 중...",
            f"📊 {m['name']} 결함 분류 중...",
            "🔬 CAM 히트맵 생성 중...",
            "✅ 최종 판정 중...",
        ]
        for i in range(101):
            time.sleep(0.018)
            prog.progress(i, text=msgs[min(i // 22, 4)])
        prog.empty()

        severe = {"밑창 마모 (2mm 이하)","심금 손상 (철심 노출)","창 분리 (입벌림)",
                  "충격 이력 발생","성능 저하 (추락 충격)","사용 시간 초과 (파과)",
                  "웨빙 마모/절단","버클 잠금 불량"}
        mild   = {"가수분해 (중창 균열/가루)","재질 열화 (백화 현상)","변색",
                  "고온 열변형","노후화 (제조 3년 경과)","흡기 저항 증가","봉제 풀림"}

        if any(d in severe for d in selected_defects):
            grade = "교체필요"
        elif any(d in mild for d in selected_defects) or (days_left < 0):
            grade = "주의"
        else:
            grade = "정상"

        st.session_state.ai_done   = True
        st.session_state.ai_grade  = grade
        st.session_state.ai_ppe    = m["name"]
        st.session_state.ai_reason = " · ".join(selected_defects) if selected_defects else "이상 없음"
        st.rerun()

    if st.session_state.ai_done and st.session_state.ai_ppe == m["name"]:
        g = st.session_state.ai_grade
        reason_txt = st.session_state.ai_reason
        conf = random.randint(88, 99)
        css = {"교체필요":"ai-box-bad","주의":"ai-box-warn","정상":"ai-box-ok"}
        ico = {"교체필요":"🔴","주의":"⚠️","정상":"✅"}
        msg = {
            "교체필요":"즉시 교체가 필요합니다. 에스크로 탭에서 바우처를 신청하세요.",
            "주의":    "이상 징후가 감지되었습니다. 면밀히 관찰 후 교체를 고려하세요.",
            "정상":    "현재 상태에서 계속 사용 가능합니다. 정기 점검일을 지켜주세요.",
        }
        st.markdown(f"""
        <div class="ai-box {css[g]}">
            <div class="ai-grade">
                {ico[g]} 진단 결과: {g}
                <span class="ai-conf">신뢰도 {conf}%</span>
            </div>
            <div class="ai-detail">
                <strong>감지 결함:</strong> {reason_txt}<br>
                <strong>대상 보호구:</strong> {m['emoji']} {m['name']}<br>
                <strong>권고사항:</strong> {msg[g]}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col_re, col_esc = st.columns([1, 1])
        with col_re:
            if st.button("🔄 재진단", key=f"retry_{key}"):
                st.session_state.ai_done = False
                st.rerun()
        with col_esc:
            if g == "교체필요":
                if st.button("💳 에스크로 신청 →", type="primary", key=f"go_esc_{key}"):
                    nav("escrow")

    if photo is None and not st.session_state.ai_done:
        st.info("📸 사진을 업로드하고 결함 항목을 선택한 후 AI 진단을 실행하세요.")


# ═══════════════════════════════════════════════════════════
# PAGE: HOME
# ═══════════════════════════════════════════════════════════
def page_home():
    today = date.today()
    score = max(60, 92 - st.session_state.total_replaced * 2)

    # ── 히어로 배너 ─────────────────────────────────────────
    subsidy_left = max(0, 120000 - st.session_state.total_replaced * 18000)
    subsidy_str = f"₩{subsidy_left:,}"
    st.markdown(f"""
    <div class="hero">
        <div class="hero-eyebrow">✦ 2026 화성특례시 산업안전 아이디어 공모전 출품작</div>
        <h1 class="hero-title">H-Safe Loop<br><span>세이프티 원클릭</span></h1>
        <p class="hero-sub">AI 보호구 수명 진단 · 에스크로 정산 · 소규모 사업장 스마트 안전관리 플랫폼</p>

        <div class="hero-kpi-row">
            <div class="hero-kpi" style="--kpi-c:linear-gradient(90deg,#3B82F6,transparent)">
                <span class="hero-kpi-icon">🛡️</span>
                <span class="hero-kpi-val">{score}<small style="font-size:0.9rem;font-weight:700;opacity:.7">점</small></span>
                <span class="hero-kpi-lbl">사업장 안전 지수</span>
            </div>
            <div class="hero-kpi" style="--kpi-c:linear-gradient(90deg,#FBBF24,transparent)">
                <span class="hero-kpi-icon">💰</span>
                <span class="hero-kpi-val" style="font-size:1.15rem">{subsidy_str}</span>
                <span class="hero-kpi-lbl">잔여 교체 보조금</span>
            </div>
            <div class="hero-kpi" style="--kpi-c:linear-gradient(90deg,#60A5FA,transparent)">
                <span class="hero-kpi-icon">🔄</span>
                <span class="hero-kpi-val">{st.session_state.total_replaced}<small style="font-size:0.9rem;font-weight:700;opacity:.7">건</small></span>
                <span class="hero-kpi-lbl">누적 교체 처리</span>
            </div>
        </div>

        <div class="hero-award">
            <div class="hero-award-seal">
                <span class="hero-award-trophy">🏆</span>
                <span class="hero-award-line1">2026 공모전</span>
                <span class="hero-award-line2">화성특례시 출품작</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── PPE 진단 카드 ────────────────────────────────────────
    sec("🦺", "보호구 선택 — 진단할 항목을 클릭하세요")

    ppe_keys = ["helmet","shoes","harness","mask"]
    cols = st.columns(4)
    for col, key in zip(cols, ppe_keys):
        m = PPE_META[key]
        label, bcls, dotcls = ppe_status(key)
        with col:
            st.markdown(f"""
            <div class="ppe-card">
                <div class="ppe-status-dot {dotcls}"></div>
                <div class="ppe-emoji-wrap">{m['emoji']}</div>
                <div class="ppe-name">{m['name']}</div>
                <div class="ppe-sub">{m['sub']}</div>
                <div class="ppe-period">교체주기 {m['label']}</div>
                <div><span class="badge {bcls}">{label}</span></div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"종류 선택 →", key=f"card_{key}", use_container_width=True):
                nav(f"{key}_type")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── 빠른 이동 ────────────────────────────────────────────
    sec("⚡", "빠른 이동")
    q1, q2 = st.columns(2)
    with q1:
        if st.button("💳  에스크로 정산 시스템", use_container_width=True):
            nav("escrow")
    with q2:
        if st.button("💬  카카오 알림톡 시뮬레이터", use_container_width=True):
            nav("kakao")

    # ── 현황 테이블 ──────────────────────────────────────────
    sec("📋", "사업장 보호구 전체 현황")
    rows = []
    for key in ["helmet","shoes","harness"]:
        m = PPE_META[key]
        pd_ = st.session_state.purchase_dates.get(key, today)
        rep = pd_ + timedelta(days=m["days"])
        left = (rep - today).days
        status_txt = "✅ 정상" if left>30 else ("⚠️ 임박" if left>0 else "🔴 교체필요")
        rows.append({
            "보호구": f"{m['emoji']} {m['name']}",
            "지급일": pd_.strftime("%Y.%m.%d"),
            "교체 예정일": rep.strftime("%Y.%m.%d"),
            "잔여(일)": str(max(left, 0)),
            "상태": status_txt,
        })
    rows.append({
        "보호구":"🎭 방독마스크","지급일":"-",
        "교체 예정일":"파과시간 계산","잔여(일)":"—","상태":"📊 계산 필요",
    })
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════
# PAGE: MASK
# ═══════════════════════════════════════════════════════════
def page_mask():
    m = PPE_META["mask"]
    st.markdown(f"""
    <div class="page-header">
        <div class="page-header-emoji">{m['emoji']}</div>
        <div>
            <div class="page-header-title">방독마스크 파과시간 계산기</div>
            <div class="page-header-sub">Breakthrough Time Calculator · 공학적 필터 수명 산출</div>
        </div>
        <div class="page-header-badge">실시간 계산</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("← 홈으로", key="mask_back"):
        nav("home")

    st.info(
        "**파과시간(Breakthrough Time)** = 유해가스가 필터 흡착층을 통과하기 시작하는 시간.\n\n"
        "단순 날짜가 아닌, **농도 · 습도 · 착용시간**에 따라 달라지는 공학적 수치입니다."
    )

    sec("🧪", "입력 파라미터")
    p1, p2, p3 = st.columns(3)
    with p1:
        base_bt = st.number_input("제조사 기준 파과시간 (분)",
                                   min_value=30, max_value=480, value=240, step=10)
        daily_min = st.number_input("일 평균 착용 시간 (분)",
                                     min_value=10, max_value=480, value=60, step=10)
    with p2:
        conc_opt = st.selectbox("유해가스 농도 수준", [
            "낮음 — TLV 이하 (×1.0)",
            "보통 — TLV 1~3배 (×0.70)",
            "높음 — TLV 3~5배 (×0.50)",
            "매우높음 — TLV 5배 초과 (×0.35)"])
        cw = {"낮음":1.0,"보통":0.70,"높음":0.50,"매우높음":0.35}[conc_opt.split(" —")[0]]
        humidity = st.slider("작업장 상대 습도 (%RH)", 20, 90, 50)
        hw = 0.85 if humidity >= 80 else (0.92 if humidity >= 65 else 1.0)
    with p3:
        used_days = st.number_input("누적 사용 일수 (일)", min_value=0, max_value=60, value=2)
        filter_type = st.selectbox("필터 타입", [
            "A형 (유기증기)","B형 (무기가스)","E형 (산성가스)","K형 (암모니아)"])
        tw = {"A형":1.0,"B형":0.92,"E형":0.95,"K형":0.90}[filter_type.split(" (")[0]]

    adj_bt     = base_bt * cw * hw * tw
    used_min   = daily_min * used_days
    remain_min = max(adj_bt - used_min, 0)
    pct_used   = min(used_min / adj_bt * 100, 100) if adj_bt > 0 else 100

    sec("📈", "계산 결과")
    r1, r2, r3, r4 = st.columns(4)
    metrics = [
        ("조정 파과시간",  f"{int(adj_bt)}분",  f"{adj_bt/60:.1f}h"),
        ("누적 사용 시간", f"{int(used_min)}분", f"{used_min/60:.1f}h"),
        ("잔여 파과시간",  f"{int(remain_min)}분" if remain_min > 0 else "⚠️ 초과",
                           f"{remain_min/60:.1f}h 남음" if remain_min > 0 else "즉시 교체"),
        ("소진률",         f"{pct_used:.1f}%", "파과 한계 기준"),
    ]
    for col, (lbl, val, delta) in zip([r1,r2,r3,r4], metrics):
        with col:
            st.metric(lbl, val, delta, delta_color="normal" if remain_min > 0 else "inverse")

    st.plotly_chart(
        gauge(used_min, adj_bt, "필터 파과 소진률", "#34D399"),
        use_container_width=True, config={"displayModeBar": False},
    )

    if remain_min == 0:
        st.error("🔴 **파과 한계 초과!** 즉시 필터를 교체하고 신선한 공기로 이동하세요.")
    elif pct_used >= 80:
        st.warning(f"⚠️ 파과 임박 — 잔여 {int(remain_min)}분. 당일 작업 후 즉시 교체 권장.")
    else:
        st.success(f"✅ 정상 — 잔여 파과시간 **{int(remain_min)}분** ({remain_min/60:.1f}시간).")

    sec("🤖", "시각 진단 (선택)")
    col_u, col_d = st.columns([1,1])
    with col_u:
        mp = st.file_uploader("필터 사진 업로드", type=["jpg","jpeg","png"], key="mask_photo")
        if mp: st.image(mp, use_container_width=True)
    with col_d:
        for d in m["defects"]:
            st.checkbox(d, key=f"mask_d_{d}")


# ═══════════════════════════════════════════════════════════
# PAGE: ESCROW
# ═══════════════════════════════════════════════════════════
def page_escrow():
    st.markdown("""
    <div class="page-header">
        <div class="page-header-emoji">💳</div>
        <div>
            <div class="page-header-title">스마트 에스크로 정산 시스템</div>
            <div class="page-header-sub">보조금 잠금 → 폐보호구 반납 인증 → 자동 정산</div>
        </div>
        <div class="page-header-badge">3단계 프로세스</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("← 홈으로", key="esc_back"):
        nav("home")

    step = st.session_state.escrow_step
    today_str = date.today().strftime("%Y년 %m월 %d일")
    pct = [0, 33, 67, 100][step]
    fill = ["#555","#00F5D4","#3B82F6","#4ADE80"][step]

    st.markdown(f"""
    <div class="esc-progress-track">
        <div class="esc-progress-fill" style="width:{pct}%;background:{fill};"></div>
    </div>
    <div class="esc-step-labels">
        <span style="color:{'#00F5D4' if step>=1 else 'inherit'}">🔒 바우처 예치</span>
        <span style="color:{'#3B82F6' if step>=2 else 'inherit'}">📸 반납 인증</span>
        <span style="color:{'#4ADE80' if step>=3 else 'inherit'}">✅ 대금 지급</span>
    </div>
    """, unsafe_allow_html=True)

    tl_items = [
        (1,"🔒","LOCK — 보조금 바우처 예치",
         "화성시 산업안전기금에서 구입 보조금이 에스크로 계좌에 잠금 처리됩니다."),
        (2,"📸","VERIFY — 폐보호구 반납 인증",
         "지정 반납소에 폐보호구를 제출하고 AI 인증 사진을 업로드합니다."),
        (3,"✅","RELEASE — 판매자 대금 지급",
         "인증 완료 후 에스크로 자금이 판매자에게 자동 정산됩니다."),
    ]

    st.markdown('<div class="tl-wrap">', unsafe_allow_html=True)
    for s, icon, title, desc in tl_items:
        if s <= step:      cls,dc = "tl-item tl-done","tl-dot tl-dot-done"
        elif s == step+1:  cls,dc = "tl-item tl-active","tl-dot tl-dot-active"
        else:              cls,dc = "tl-item tl-pending","tl-dot"
        if step == 0 and s == 1: cls,dc = "tl-item tl-active","tl-dot tl-dot-active"
        st.markdown(f"""
        <div class="{cls}">
            <span class="{dc}">{icon}</span>
            <div class="tl-step-title">{title}</div>
            <div class="tl-step-sub">{desc}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    if step == 0:
        sec("📝", "교체 신청 정보")
        ec1, ec2 = st.columns(2)
        with ec1:
            st.selectbox("교체 보호구", [v["name"] for v in PPE_META.values()])
        with ec2:
            st.selectbox("결함 사유", ["밑창 마모","충격 이력","파과 초과","노후화","기타"])
        if st.button("🔒 교체 신청 & 바우처 에스크로 예치", type="primary", use_container_width=True):
            with st.spinner("화성시 에스크로 서버와 보안 통신 중..."):
                time.sleep(1.8)
            st.session_state.escrow_step = 1
            st.rerun()

    elif step == 1:
        sec("📸", "폐보호구 반납 인증")
        st.success(f"🔒 **예치 완료** — 계좌: **HS-ESCROW-{random.randint(1000,9999)}** | {today_str}")
        ic1, ic2 = st.columns([1,1])
        with ic1:
            cert = st.file_uploader("반납 인증 사진 업로드", type=["jpg","jpeg","png"], key="cert")
            if cert: st.image(cert, use_container_width=True)
        with ic2:
            if cert:
                st.markdown("""
                **📄 송장 자동 대조 (시뮬레이션)**

                | 항목 | 내용 |
                |---|---|
                | 반납소 | 우정읍 안전센터 #03 |
                | 수령 담당자 | 김○○ 안전관리사 |
                | 무게 측정 | 약 0.85 kg |
                | 분류 코드 | ABS-PPE-2026 |
                """)
        if cert:
            if st.button("📤 AI 반납 인증 제출", type="primary", use_container_width=True):
                with st.spinner("🤖 AI 분석 중..."):
                    time.sleep(2.5)
                st.session_state.escrow_step = 2
                st.session_state.total_replaced += 1
                st.session_state.total_recycled += 0.85
                st.rerun()

    elif step == 2:
        st.success(f"📸 **인증 완료** — AI 신뢰도: **98.4%** | {today_str}")
        sec("✅", "최종 대금 지급 승인")
        st.markdown("""
        <div style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);
                    border-radius:16px;padding:1.3rem 1.5rem;">
            <table style="width:100%;border-collapse:collapse;font-size:0.86rem;">
                <tr><td style="color:rgba(255,255,255,0.4);padding:7px 0;width:40%">지급 대상</td>
                    <td style="font-weight:700;color:#F0F4FF">보호구 인증 판매업체</td></tr>
                <tr><td style="color:rgba(255,255,255,0.4);padding:7px 0">지원 금액</td>
                    <td style="font-weight:800;color:#4ADE80">보조금 전액 (에스크로 자동 정산)</td></tr>
                <tr><td style="color:rgba(255,255,255,0.4);padding:7px 0">정산 방식</td>
                    <td style="font-weight:700;color:#F0F4FF">에스크로 즉시 해제</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("✅ 대금 지급 최종 승인", type="primary", use_container_width=True):
            with st.spinner("정산 처리 중..."):
                time.sleep(1.5)
            st.session_state.escrow_step = 3
            st.session_state.esg_done = True
            st.session_state.total_co2 += 0.5
            st.rerun()

    elif step == 3:
        st.balloons()
        st.success(
            f"🎉 **정산 완료!** 대금이 판매자에게 지급되었습니다.\n\n"
            f"- 지급 일시: {today_str}  \n"
            f"- 처리 방식: 에스크로 자동 정산 ✅  \n"
            f"- ESG 기여: 탄소 저감 **+0.5 kg CO₂** 등록 완료"
        )
        bc1, bc2 = st.columns(2)
        with bc1:
            if st.button("🌿 ESG 리포트 보기", type="primary", use_container_width=True):
                nav("esg")
        with bc2:
            if st.button("🔄 새 교체 신청", use_container_width=True):
                st.session_state.escrow_step = 0
                st.rerun()


# ═══════════════════════════════════════════════════════════
# PAGE: ESG
# ═══════════════════════════════════════════════════════════
def page_esg():
    st.markdown("""
    <div class="page-header">
        <div class="page-header-emoji">🌿</div>
        <div>
            <div class="page-header-title">ESG 자원 순환 리포트</div>
            <div class="page-header-sub">탄소 저감 · 플라스틱 자원화 · 화성시 ESG 플랫폼 연동</div>
        </div>
        <div class="page-header-badge">실적 자동 등록</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("← 홈으로", key="esg_back"):
        nav("home")

    if not st.session_state.esg_done:
        st.info("♻️ 에스크로 정산을 완료하면 ESG 리포트가 자동 생성됩니다.")
        if st.button("💳 에스크로 정산 페이지로 →", type="primary"):
            nav("escrow")
        return

    sec("🌍", "환경 기여 지표")
    g1, g2, g3 = st.columns(3)
    for col, val, lbl, icon in zip(
        [g1, g2, g3],
        [f"{st.session_state.total_co2:.1f} kg",
         f"{st.session_state.total_recycled:.1f} kg",
         f"{st.session_state.total_replaced}건"],
        ["탄소 배출권 저감 (CO₂)", "플라스틱 자원화 (ABS·PP)", "누적 교체 처리"],
        ["☁️", "♻️", "🔧"],
    ):
        with col:
            st.markdown(f"""
            <div class="esg-card">
                <div class="esg-icon">{icon}</div>
                <div class="esg-val">{val}</div>
                <div class="esg-label">{lbl}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    sec("♻️", "자원 순환 흐름도 (Sankey)")
    fig_sk = go.Figure(go.Sankey(
        arrangement="snap",
        node=dict(
            pad=18, thickness=18,
            line=dict(color="rgba(0,0,0,0)", width=0),
            label=["폐보호구 반납","수거 & 분류","ABS 플라스틱","탄성 포장재","탄소배출권","재생 펠릿"],
            color=["#0369A1","#00F5D4","#4ADE80","#A78BFA","#FBBF24","#3B82F6"],
        ),
        link=dict(
            source=[0, 1, 2, 2, 2],
            target=[1, 2, 3, 4, 5],
            value= [st.session_state.total_recycled,
                    st.session_state.total_recycled,
                    round(st.session_state.total_recycled*0.35,1),
                    round(st.session_state.total_co2,1),
                    round(st.session_state.total_recycled*0.45,1)],
            color=["rgba(0,245,212,0.3)","rgba(0,245,212,0.3)",
                   "rgba(74,222,128,0.3)","rgba(167,139,250,0.3)","rgba(251,191,36,0.3)"],
        ),
    ))
    fig_sk.update_layout(
        height=300, margin=dict(t=10,b=10,l=10,r=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"size":12,"family":"Inter","color":"rgba(255,255,255,0.6)"},
    )
    st.plotly_chart(fig_sk, use_container_width=True, config={"displayModeBar": False})

    sec("🗺️", "화성시 반납 현황 지도")
    random.seed(42)
    hm = pd.DataFrame({
        "지역":    ["향남읍","우정읍","팔탄면","양감면","마도면","송산면","서신면","남양읍","동탄","발안"],
        "위도":    [37.06,37.10,37.13,37.05,37.11,37.18,37.12,37.20,37.23,37.08],
        "경도":    [126.97,126.87,126.95,126.90,126.82,126.81,126.76,126.80,127.07,126.99],
        "반납건수":[random.randint(2,20) for _ in range(10)],
        "안전점수":[random.randint(72,98) for _ in range(10)],
    })
    fig_map = px.scatter_mapbox(
        hm, lat="위도", lon="경도",
        size="반납건수", color="안전점수",
        color_continuous_scale=["#F87171","#00F5D4","#4ADE80"],
        range_color=[70,100], size_max=28,
        hover_name="지역",
        hover_data={"반납건수":True,"안전점수":True,"위도":False,"경도":False},
        zoom=10, center={"lat":37.12,"lon":126.90},
        mapbox_style="open-street-map",
    )
    fig_map.update_layout(
        height=380, margin=dict(t=10,b=10,l=10,r=10),
        coloraxis_colorbar=dict(title="안전점수", tickfont=dict(color="rgba(255,255,255,0.6)")),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_map, use_container_width=True, config={"displayModeBar": False})

    sec("📈", "월별 누적 현황")
    months = ["1월","2월","3월","4월","5월"]
    n = st.session_state.total_replaced
    rep_list = [1, 1, 2, 3, n]
    rec_list = [0.6, 0.6, 1.4, 2.1, st.session_state.total_recycled]
    co2_list = [0.3, 0.3, 0.7, 1.2, st.session_state.total_co2]

    fig_b = go.Figure()
    fig_b.add_trace(go.Bar(name="교체 건수", x=months, y=rep_list,
                           marker_color="rgba(59,130,246,0.7)", yaxis="y",
                           marker_line_width=0))
    fig_b.add_trace(go.Scatter(name="재활용량(kg)", x=months, y=rec_list,
                               mode="lines+markers",
                               line=dict(color="#00F5D4", width=2.5),
                               marker=dict(size=7, color="#00F5D4"), yaxis="y2"))
    fig_b.add_trace(go.Scatter(name="탄소저감(kg)", x=months, y=co2_list,
                               mode="lines+markers",
                               line=dict(color="#4ADE80", width=2, dash="dot"),
                               marker=dict(size=5, color="#4ADE80"), yaxis="y2"))
    fig_b.update_layout(
        height=280,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,255,255,0.02)",
        margin=dict(t=20,b=20,l=20,r=60),
        legend=dict(orientation="h", y=-0.25,
                    font=dict(size=11, color="rgba(255,255,255,0.5)")),
        yaxis=dict(title="교체 건수",
                   titlefont=dict(color="rgba(59,130,246,0.7)", size=11),
                   tickfont=dict(size=10, color="rgba(255,255,255,0.3)"),
                   gridcolor="rgba(255,255,255,0.04)"),
        yaxis2=dict(title="kg",
                    titlefont=dict(color="#00F5D4", size=11),
                    overlaying="y", side="right",
                    tickfont=dict(size=10, color="rgba(255,255,255,0.3)"),
                    gridcolor="rgba(0,0,0,0)"),
        xaxis=dict(showgrid=False, tickfont=dict(color="rgba(255,255,255,0.4)")),
    )
    st.plotly_chart(fig_b, use_container_width=True, config={"displayModeBar": False})

    st.success(
        f"🌱 **H-Safe Loop 누적 환경 성과** — "
        f"총 {st.session_state.total_replaced}건 처리 | "
        f"재활용 {st.session_state.total_recycled:.1f} kg | "
        f"탄소 저감 {st.session_state.total_co2:.1f} kg CO₂\n\n"
        "해당 실적은 화성시 ESG 통합 플랫폼에 자동 등록됩니다."
    )


# ═══════════════════════════════════════════════════════════
# PAGE: KAKAO — 카카오 알림톡 D-day 시뮬레이터
# ═══════════════════════════════════════════════════════════

# 알림 이력 샘플 데이터 (모듈 레벨 상수)
_KAKAO_HISTORY = [
    ("김OO","⛑️ 안전모",  "D-30","2026.04.16","09:30","교체 주기 30일 전 안내 알림 발송.",       True,  "hi-safe",  "hs-safe",  "📢"),
    ("이OO","👟 안전화",  "D-7", "2026.05.09","09:15","⚠️ 교체 주기 7일 전 경고 알림 발송.",      True,  "hi-warn",  "hs-warn",  "⚠️"),
    ("박OO","🔗 안전대",  "D-3", "2026.05.13","08:45","🚨 3일 전 경고. AI 진단 및 바우처 신청 권고.",True, "hi-alert", "hs-alert", "🚨"),
    ("최OO","⛑️ 안전모",  "D-1", "2026.05.15","07:30","🔥 D-1 위험 알림. 즉시 교체 요청.",         False, "hi-crit",  "hs-crit",  "🔥"),
    ("정OO","👟 안전화",  "당일","2026.05.16","08:00","❌ 교체 기한 당일 최종 경고 알림 발송.",     False, "hi-crit",  "hs-crit",  "❌"),
    ("김OO","🔗 안전대",  "D-7", "2026.05.10","10:20","⚠️ 안전대 교체 주기 7일 전 알림 발송.",     True,  "hi-warn",  "hs-warn",  "⚠️"),
    ("이OO","🎭 방독마스크","D-3","2026.05.14","11:00","🚨 방독마스크 파과시간 3일 전 경고 발송.",  True,  "hi-alert", "hs-alert", "🚨"),
    ("최OO","👟 안전화",  "D-30","2026.04.20","08:55","교체 주기 30일 전 첫 번째 안내 알림.",       True,  "hi-safe",  "hs-safe",  "📢"),
]


def _kakao_card_html(stage_key: str, worker: str, ppe_name: str, ppe_emoji: str) -> str:
    """stage_key: 'none' | 'D-7' | 'D-3' | 'D-1' | '당일'"""
    import datetime as _dt
    now_str = _dt.datetime.now().strftime("%H:%M")

    if stage_key == "none":
        return """
        <div class="phone-empty">
            <span class="phone-empty-icon">🔔</span>
            알림이 없습니다<br>
            <span style="font-size:0.7rem;margin-top:4px;display:block;">
                보호구 상태가 정상입니다
            </span>
        </div>"""

    configs = {
        "D-7": {
            "lbl_cls":"kl-warn", "lbl":"⚠️ 주의 알림",
            "title":f"{ppe_emoji} 교체 주기 D-7 안내",
            "body":(f"<b>{worker}</b> 근로자님,<br>"
                    f"사용 중인 <b>{ppe_name}</b>의<br>"
                    f"권장 교체 주기가 <b>7일</b> 남았습니다.<br><br>"
                    f"현장 수거 센터의 재고가 확인되었으니<br>"
                    f"여유 있을 때 신청해 주세요."),
            "btn1":"📋 바우처 신청하기","btn2":"나중에 알림받기",
        },
        "D-3": {
            "lbl_cls":"kl-alert","lbl":"🚨 경고 알림",
            "title":f"{ppe_emoji} 교체 주기 D-3 — 긴급",
            "body":(f"<b>{worker}</b> 근로자님,<br>"
                    f"<b>{ppe_name}</b> 교체 기한 <b>3일 전</b>입니다!<br><br>"
                    f"마모도가 심할 경우 AI 진단 사진을 찍어<br>"
                    f"에스크로 바우처를 <b>지금 즉시</b> 신청하세요."),
            "btn1":"🤖 AI 진단 + 바우처 신청","btn2":"반납소 위치 확인",
        },
        "D-1": {
            "lbl_cls":"kl-crit","lbl":"🔥 위험 알림",
            "title":f"{ppe_emoji} 교체 주기 D-1 — 즉시 조치",
            "body":(f"<b>{worker}</b> 근로자님,<br>"
                    f"<b>{ppe_name}</b> 교체 기한 <b>내일</b>입니다!<br><br>"
                    f"미교체 시 산업안전보건법 기준<br>"
                    f"위반 우려가 있습니다.<br>"
                    f"오늘 퇴근 전 폐보호구를 반납하고<br>"
                    f"새 장비로 수령하세요."),
            "btn1":"🔴 즉시 교체 신청하기","btn2":"관리자에게 보고",
        },
        "당일": {
            "lbl_cls":"kl-crit","lbl":"❌ 치명적 경고",
            "title":f"{ppe_emoji} 교체 기한 당일 — 최종 경고",
            "body":(f"<b>{worker}</b> 근로자님,<br>"
                    f"<b>{ppe_name}</b> 교체 기한이<br>"
                    f"<b>오늘</b>입니다!<br><br>"
                    f"⛔ 기한 초과 장비 착용은<br>"
                    f"산업안전보건법 위반입니다.<br>"
                    f"오늘 퇴근 전까지 즉시 교체하세요."),
            "btn1":"⛔ 즉시 교체 신청하기","btn2":"안전관리자 직통 연락",
        },
    }
    c = configs[stage_key]
    return f"""
    <div class="kakao-card">
        <div class="kakao-header">
            <div class="kakao-k-logo">K</div>
            <div class="kakao-header-text">
                <div class="kakao-brand">화성시 H-Safe Loop</div>
                <div class="kakao-verified">✓ 공식 채널 · 알림톡</div>
            </div>
            <div class="kakao-time">{now_str}</div>
        </div>
        <div class="kakao-body">
            <span class="kakao-alert-label {c['lbl_cls']}">{c['lbl']}</span>
            <div class="kakao-msg-title">{c['title']}</div>
            <div class="kakao-msg-body">{c['body']}</div>
            <div class="kakao-divider"></div>
            <div class="kakao-btn-area">
                <div class="kakao-btn-primary">{c['btn1']}</div>
                <div class="kakao-btn-secondary">{c['btn2']}</div>
            </div>
        </div>
        <div class="kakao-footer">
            화성시 산업안전과 · 본 메시지는 발신 전용입니다<br>
            수신 거부: 화성시 안전포털 설정 메뉴
        </div>
    </div>"""


def page_kakao():
    st.markdown("""
    <div class="page-header">
        <div class="page-header-emoji">💬</div>
        <div>
            <div class="page-header-title">카카오 알림톡 D-day 시뮬레이터</div>
            <div class="page-header-sub">보호구 교체 주기별 단계적 알림 · 심사위원 발표용 시연 도구</div>
        </div>
        <div class="page-header-badge">실시간 시연</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("← 홈으로", key="kakao_back"):
        nav("home")

    # 세션 초기화
    if "kakao_stage" not in st.session_state:
        st.session_state.kakao_stage = "none"
    if "kakao_ppe_key" not in st.session_state:
        st.session_state.kakao_ppe_key = "helmet"
    if "kakao_worker" not in st.session_state:
        st.session_state.kakao_worker = "김OO"

    # ── 좌우 레이아웃 ───────────────────────────────────────
    ctrl_col, phone_col = st.columns([1.15, 0.85])

    with ctrl_col:
        sec("⚙️", "시연 설정")
        w_col, p_col = st.columns(2)
        with w_col:
            worker = st.selectbox(
                "👷 근로자명 (시연용)",
                ["김OO", "이OO", "박OO", "최OO", "정OO"],
                index=["김OO","이OO","박OO","최OO","정OO"].index(
                    st.session_state.kakao_worker),
            )
            st.session_state.kakao_worker = worker
        with p_col:
            ppe_name_sel = st.selectbox(
                "🦺 보호구 종류",
                [PPE_META[k]["name"] for k in ["helmet","shoes","harness","mask"]],
            )
            key_map = {PPE_META[k]["name"]: k for k in PPE_META}
            st.session_state.kakao_ppe_key = key_map[ppe_name_sel]

        ppe_k = st.session_state.kakao_ppe_key
        m = PPE_META[ppe_k]

        sec("📱", "잔여 수명 설정 (시연용 슬라이더)")
        st.caption("단계를 선택하면 해당 시점의 카카오 알림톡이 오른쪽 스마트폰에 실시간으로 표시됩니다.")

        # 단계 버튼 — 5개 열
        stage_opts = [
            ("none", "✅", "정상",   "30일+", "ds-safe"),
            ("D-7",  "⚠️", "D-7",    "주의",  "ds-warn"),
            ("D-3",  "🚨", "D-3",    "경고",  "ds-alert"),
            ("D-1",  "🔥", "D-1",    "위험",  "ds-crit"),
            ("당일", "❌", "D-당일", "치명적","ds-crit"),
        ]
        btn_cols = st.columns(5)
        for col, (sk, icon, days, lbl, cls) in zip(btn_cols, stage_opts):
            active = "ds-active" if st.session_state.kakao_stage == sk else ""
            col.markdown(f"""
            <div class="demo-stage-btn {cls} {active}">
                <span class="ds-icon">{icon}</span>
                <span class="ds-days">{days}</span>
                <span class="ds-lbl">{lbl}</span>
            </div>
            """, unsafe_allow_html=True)
            if col.button(f"{days}", key=f"ks_{sk}", use_container_width=True):
                st.session_state.kakao_stage = sk
                st.rerun()

        # 현재 단계 설명 카드
        stage = st.session_state.kakao_stage
        stage_info = {
            "none": ("rgba(74,222,128,0.08)",  "rgba(74,222,128,0.25)",  "#4ADE80",
                     "✅ 정상 상태", "알림 발송 대상 없음 — 보호구가 안전하게 관리되고 있습니다."),
            "D-7":  ("rgba(251,191,36,0.08)",  "rgba(251,191,36,0.3)",   "#FBBF24",
                     "⚠️ 주의 단계 (D-7)", f"{worker}님에게 '{m['name']} 교체 주기 7일 전 안내' 알림톡이 발송됩니다."),
            "D-3":  ("rgba(249,115,22,0.08)",   "rgba(249,115,22,0.35)",   "#F97316",
                     "🚨 경고 단계 (D-3)", f"{worker}님에게 '{m['name']} 3일 전 경고' 알림과 함께 AI 진단 및 바우처 신청 링크가 전송됩니다."),
            "D-1":  ("rgba(248,113,113,0.1)",  "rgba(248,113,113,0.35)", "#F87171",
                     "🔥 위험 단계 (D-1)", f"{worker}님에게 '{m['name']} D-1 위험' 알림이 발송되며 산업안전보건법 위반 경고가 포함됩니다."),
            "당일": ("rgba(248,113,113,0.14)", "rgba(248,113,113,0.5)",  "#F87171",
                     "❌ 치명적 위험 (당일)", f"⛔ {worker}님에게 최종 경고 알림 발송! 당일 미교체 시 법 위반. 안전관리자 즉시 보고 요청."),
        }
        bg, bc, tc, title, desc = stage_info[stage]
        st.markdown(f"""
        <div style="background:{bg};border:1px solid {bc};border-radius:14px;
                    padding:1rem 1.2rem;margin-top:0.8rem;">
            <div style="font-size:0.88rem;font-weight:800;color:{tc};margin-bottom:0.4rem;">
                {title}
            </div>
            <div style="font-size:0.8rem;color:rgba(255,255,255,0.6);line-height:1.6;">
                {desc}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # 발송 시뮬레이션 버튼
        if stage != "none":
            if st.button("📤 알림톡 발송 시뮬레이션", type="primary", use_container_width=True):
                with st.spinner("카카오 알림톡 서버와 통신 중..."):
                    time.sleep(1.2)
                st.success(f"✅ **발송 완료!** {worker}님 ({m['name']}) — {stage} 알림이 성공적으로 발송되었습니다.")
        else:
            st.button("📤 알림톡 발송 시뮬레이션", disabled=True, use_container_width=True)
            st.caption("정상 상태에서는 알림이 발송되지 않습니다.")

    with phone_col:
        sec("📲", "스마트폰 미리보기")
        now_time = date.today().strftime("%H:%M") if True else "09:30"
        import datetime as _dt2
        now_time = _dt2.datetime.now().strftime("%H:%M")

        notif_html = _kakao_card_html(
            stage,
            st.session_state.kakao_worker,
            m["name"],
            m["emoji"],
        )
        st.markdown(f"""
        <div class="phone-shell">
            <div class="phone-notch"></div>
            <div class="phone-screen">
                <div class="phone-statusbar">
                    <span class="phone-statusbar-time">{now_time}</span>
                    <span class="phone-statusbar-icons">▲ WiFi ▮▮▮▮ 100%</span>
                </div>
                <div class="phone-appbar">알림 센터</div>
                {notif_html}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── 알림 발송 이력 ───────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    sec("📋", "알림 발송 이력 — 관리자 모니터링")
    st.caption("사업장 근로자 전체에게 발송된 알림 이력을 실시간으로 확인할 수 있습니다.")

    # 요약 지표
    m1, m2, m3, m4 = st.columns(4)
    total     = len(_KAKAO_HISTORY)
    read_cnt  = sum(1 for r in _KAKAO_HISTORY if r[7])
    crit_cnt  = sum(1 for r in _KAKAO_HISTORY if r[2] in ("D-1","당일"))
    warn_cnt  = sum(1 for r in _KAKAO_HISTORY if r[2] in ("D-7","D-3"))
    for col, val, lbl in zip(
        [m1, m2, m3, m4],
        [str(total), str(read_cnt), str(warn_cnt), str(crit_cnt)],
        ["총 발송 건수", "읽음 확인", "주의/경고", "위험/당일"],
    ):
        with col:
            st.metric(lbl, val)

    st.markdown("<br>", unsafe_allow_html=True)

    # 이력 타임라인
    for row in _KAKAO_HISTORY:
        worker_h, ppe_h, stage_h, date_h, time_h, msg_h, is_read, icon_cls, stage_cls, icon_emoji = row
        read_cls   = "hb-read" if is_read else "hb-sent"
        read_label = "읽음 ✓" if is_read else "발송완료"
        st.markdown(f"""
        <div class="hist-item">
            <div class="hist-icon-wrap {icon_cls}">{icon_emoji}</div>
            <div class="hist-content">
                <div class="hist-row1">
                    <span class="hist-name">{worker_h}</span>
                    <span class="hist-time">{date_h} {time_h}</span>
                </div>
                <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.2rem;">
                    <span class="hist-stage {stage_cls}">{stage_h}</span>
                    <span style="font-size:0.72rem;color:rgba(255,255,255,0.35);">·</span>
                    <span style="font-size:0.73rem;color:rgba(255,255,255,0.45);">{ppe_h}</span>
                </div>
                <div class="hist-msg">{msg_h}</div>
            </div>
            <span class="hist-read-badge {read_cls}">{read_label}</span>
        </div>
        """, unsafe_allow_html=True)

    # 표 형태 추가 보기
    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("📊 표 형태로 보기"):
        df_hist = pd.DataFrame([
            {
                "발송일시":    f"{r[3]} {r[4]}",
                "근로자":      r[0],
                "보호구":      r[1],
                "알림단계":    r[2],
                "발송내용":    r[5],
                "상태":        "읽음 ✓" if r[7] else "발송완료",
            }
            for r in _KAKAO_HISTORY
        ])
        st.dataframe(df_hist, use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════
# PAGE: SPLASH — 사업장 선택
# ═══════════════════════════════════════════════════════════
def page_splash():
    # ── 1) CSS 주입: 배경 애니메이션 + 위젯 스타일 ──────────
    st.markdown("""
<style>
/* 스플래시: 헤더·푸터 숨김 */
header[data-testid="stHeader"], footer,
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display:none !important; }

/* 전체 앱 배경 */
.stApp {
    background:#060D19 !important;
    overflow:hidden;
}

/* 움직이는 gradient orb 배경 */
.stApp::before {
    content:'';
    position:fixed; inset:0; z-index:0; pointer-events:none;
    background:
        radial-gradient(ellipse 65% 55% at 8% 8%,  rgba(10,132,255,0.30) 0%, transparent 58%),
        radial-gradient(ellipse 60% 55% at 92% 92%, rgba(94,92,230,0.32) 0%, transparent 58%),
        radial-gradient(ellipse 42% 42% at 75% 18%, rgba(100,210,255,0.18) 0%, transparent 52%);
    animation:sp-orb 10s ease-in-out infinite alternate;
}
@keyframes sp-orb {
    0%   { opacity:1;   transform:scale(1); }
    100% { opacity:.80; transform:scale(1.05); }
}

/* 격자 */
.stApp::after {
    content:''; position:fixed; inset:0; z-index:0; pointer-events:none;
    background-image:
        linear-gradient(rgba(255,255,255,.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,.025) 1px, transparent 1px);
    background-size:52px 52px;
}

/* 콘텐츠 레이어 */
section[data-testid="stMain"],
div[data-testid="stAppViewBlockContainer"] {
    background:transparent !important;
    position:relative; z-index:1;
}
div[data-testid="stAppViewBlockContainer"] {
    max-width:520px !important; margin:0 auto !important; padding-top:0 !important;
}
section[data-testid="stMain"] > div:first-child { padding-top:0 !important; }

/* 입력창 스타일 */
div[data-testid="stTextInput"] input {
    background:rgba(255,255,255,.07) !important;
    border:1.5px solid rgba(255,255,255,.18) !important;
    border-radius:14px !important; color:#fff !important;
    font-size:1rem !important; text-align:center;
    padding:.75rem 1rem !important;
}
div[data-testid="stTextInput"] input:focus {
    border-color:rgba(10,132,255,.8) !important;
    box-shadow:0 0 0 3px rgba(10,132,255,.18) !important;
    outline:none !important;
}
div[data-testid="stTextInput"] input::placeholder { color:rgba(255,255,255,.3) !important; }

/* 로고 링 회전 + shimmer */
@keyframes sp-spin    { to { transform:rotate(360deg); } }
@keyframes sp-shimmer { to { background-position:200% center; } }
</style>
""", unsafe_allow_html=True)

    # ── 2) 비주얼 영역 (st.html — 아이프레임 자급자족, 인라인 스타일+keyframes) ───
    st.html("""
<style>
  /* iframe 배경 투명 */
  html, body { margin:0; padding:0; background:transparent; overflow:hidden; }
  @keyframes sp-spin    { to { transform:rotate(360deg); } }
  @keyframes sp-shimmer { from{background-position:0% center} to{background-position:200% center} }
  @keyframes sp-fadein  { from{opacity:0;transform:translateY(20px)} to{opacity:1;transform:translateY(0)} }
</style>
<div style="font-family:'Inter',system-ui,sans-serif;
            display:flex;flex-direction:column;align-items:center;justify-content:center;
            text-align:center;padding:2rem 1.5rem 1rem;
            animation:sp-fadein .7s cubic-bezier(.16,1,.3,1) both;">

  <!-- 로고 링 -->
  <div style="width:90px;height:90px;border-radius:50%;
              background:conic-gradient(from 0deg,#0A84FF,#64D2FF 25%,#5E5CE6 55%,#30D158 78%,#0A84FF);
              padding:3px;margin:0 auto 1.6rem;
              box-shadow:0 0 55px rgba(10,132,255,.55),0 0 120px rgba(10,132,255,.20);
              animation:sp-spin 7s linear infinite;">
    <div style="width:100%;height:100%;border-radius:50%;background:#060D19;
                display:flex;align-items:center;justify-content:center;font-size:2.4rem;">
      ⛑️
    </div>
  </div>

  <!-- 공모전 배지 -->
  <div style="display:inline-block;
              background:rgba(10,132,255,.1);border:1px solid rgba(10,132,255,.38);
              border-radius:20px;padding:5px 18px;
              font-size:.68rem;font-weight:800;color:#64D2FF;
              letter-spacing:1px;text-transform:uppercase;margin-bottom:1.1rem;">
    ✦ 2026 화성특례시 산업안전 아이디어 공모전
  </div>

  <!-- 타이틀 -->
  <h1 style="font-size:clamp(2rem,7vw,2.8rem);font-weight:900;color:#ffffff;
             letter-spacing:-2px;line-height:.95;margin:0 0 .2rem;
             font-family:'Inter',system-ui,sans-serif;">
    H-Safe Loop
  </h1>

  <!-- 서브타이틀 shimmer (블루 계열) -->
  <div style="font-size:clamp(1rem,3.5vw,1.55rem);font-weight:900;
              background:linear-gradient(90deg,#0A84FF,#64D2FF,#5E5CE6,#0A84FF);
              background-size:200% auto;
              -webkit-background-clip:text;-webkit-text-fill-color:transparent;
              background-clip:text;
              animation:sp-shimmer 3s linear infinite;
              letter-spacing:-.3px;margin-bottom:1.3rem;
              font-family:'Inter',system-ui,sans-serif;">
    세이프티 원클릭
  </div>

  <!-- 설명 — ESG·카카오 제거 -->
  <p style="font-size:.82rem;color:rgba(255,255,255,.38);
            line-height:1.9;margin:0 0 .4rem;font-weight:500;
            font-family:'Inter',system-ui,sans-serif;">
    <b style="color:rgba(255,255,255,.72);font-weight:700;">AI 보호구 수명 진단</b>
    &nbsp;·&nbsp;
    <b style="color:rgba(255,255,255,.72);font-weight:700;">에스크로 정산</b>
    <br>소규모 사업장을 위한 스마트 안전관리 플랫폼
  </p>

  <div style="margin-top:.9rem;font-size:.75rem;font-weight:700;
              color:rgba(255,255,255,.38);letter-spacing:.4px;
              font-family:'Inter',system-ui,sans-serif;">
    🏭 사업장명을 입력하고 시작하세요
  </div>
</div>
""")

    # ── 3) Streamlit 위젯: 입력창 + 버튼 ─────────────────────
    col_l, col_c, col_r = st.columns([1, 4, 1])
    with col_c:
        custom = st.text_input(
            "사업장명",
            placeholder="예: 화성 1공장 / ○○건설 3공구",
            label_visibility="collapsed",
            key="wp_custom_input",
        )
        if st.button("입장하기  →", type="primary", use_container_width=True, key="wp_enter"):
            st.session_state.workplace_name = custom.strip() or "내 사업장"
            st.session_state.workplace_selected = True
            st.rerun()

    st.html("""
<div style="text-align:center;margin-top:1.2rem;
            font-size:.6rem;color:rgba(255,255,255,.2);letter-spacing:.3px;">
  H-Safe Loop · AI 보호구 순환 플랫폼 · 2026 화성특례시
</div>
""")


# ═══════════════════════════════════════════════════════════
# PAGE: PPE 종류 선택  (모든 HTML → st.html + 인라인 스타일)
# ═══════════════════════════════════════════════════════════
def _subtype_card_html(tag: str, name: str, desc: str, tag_color: str = "#60A5FA") -> str:
    """인라인 스타일만 사용하는 서브타입 카드 HTML 반환."""
    desc_escaped = desc.replace("\n", "<br>")
    return f"""
<div style="background:rgba(255,255,255,0.06);
            border:1.5px solid rgba(255,255,255,0.12);
            border-radius:16px;padding:1.1rem 1.2rem;
            margin-bottom:.3rem;min-height:130px;">
  <span style="display:inline-block;font-size:.58rem;font-weight:800;
               padding:2px 10px;border-radius:20px;margin-bottom:.55rem;
               background:rgba(96,165,250,.13);color:{tag_color};
               border:1px solid {tag_color}40;letter-spacing:.4px;
               text-transform:uppercase;">{tag}</span>
  <div style="font-size:1rem;font-weight:900;color:#F0F4FF;
              letter-spacing:-.2px;margin-bottom:.35rem;
              font-family:'Inter',system-ui,sans-serif;">{name}</div>
  <div style="font-size:.73rem;color:rgba(255,255,255,0.55);
              line-height:1.55;font-family:'Inter',system-ui,sans-serif;">{desc_escaped}</div>
</div>"""


def page_ppe_type(key: str):
    m = PPE_META[key]
    subtypes = PPE_SUBTYPES[key]
    wp = st.session_state.get("workplace_name", "")
    accent = m.get("color", "#60A5FA")

    # ── 페이지 헤더 (인라인 스타일) ─────────────────────────
    st.html(f"""
<div style="display:flex;align-items:center;gap:1rem;
            background:rgba(255,255,255,0.04);
            border:1px solid rgba(255,255,255,0.09);
            border-radius:18px;padding:1.1rem 1.4rem;
            margin-bottom:.5rem;font-family:'Inter',system-ui,sans-serif;">
  <div style="font-size:2.2rem;line-height:1;">{m['emoji']}</div>
  <div style="flex:1;">
    <div style="font-size:1.15rem;font-weight:900;color:#F0F4FF;
                letter-spacing:-.4px;">{m['name']} 종류 선택</div>
    <div style="font-size:.75rem;color:rgba(255,255,255,0.45);margin-top:2px;">
      {wp} · 사용 중인 보호구 종류를 선택하세요
    </div>
  </div>
  <div style="font-size:.65rem;font-weight:800;color:{accent};
              background:rgba(255,255,255,.05);
              border:1px solid {accent}50;border-radius:10px;
              padding:4px 12px;letter-spacing:.3px;white-space:nowrap;">{m['sub']}</div>
</div>
""")

    c1, c2 = st.columns([1, 5])
    with c1:
        if st.button("← 홈", key=f"type_back_{key}"):
            nav("home")

    st.write("")

    # ── 헬멧·안전화 — 플랫 리스트 ───────────────────────────
    if key in ("helmet", "shoes"):
        n_cols = 4 if key == "helmet" else 3
        cols = st.columns(n_cols)
        for idx, sub in enumerate(subtypes):
            with cols[idx % n_cols]:
                st.html(_subtype_card_html(sub["tag"], sub["name"], sub["desc"], accent))
                if st.button("✓ 선택", key=f"st_{key}_{sub['key']}",
                             use_container_width=True, type="primary"):
                    st.session_state.ppe_subtype[key] = sub["name"]
                    nav(key)

    # ── 안전대·방독마스크 — 그룹별 ──────────────────────────
    else:
        for group_data in subtypes:
            grp   = group_data["group"]
            clr   = group_data.get("color", "#60A5FA")
            items = group_data["items"]

            st.html(f"""
<div style="margin:1.2rem 0 .6rem;">
  <span style="display:inline-block;font-size:.7rem;font-weight:800;
               padding:4px 14px;border-radius:0 10px 10px 0;
               background:rgba(255,255,255,.05);color:{clr};
               border-left:3px solid {clr};letter-spacing:.4px;">{grp}</span>
</div>
""")
            item_cols = st.columns(len(items))
            for col, sub in zip(item_cols, items):
                with col:
                    st.html(_subtype_card_html(grp, sub["name"], sub["desc"], clr))
                    if st.button("✓ 선택", key=f"st_{key}_{sub['key']}",
                                 use_container_width=True, type="primary"):
                        st.session_state.ppe_subtype[key] = f"{grp} · {sub['name']}"
                        nav(key)

    # ── 현재 선택 표시 ───────────────────────────────────────
    current = st.session_state.ppe_subtype.get(key)
    if current:
        st.success(f"✅ 현재 선택: **{current}** — 변경하려면 위에서 다시 선택하세요.")


# ─────────────────────────────────────────────────────────────
# 페이지 라우터
# ─────────────────────────────────────────────────────────────
PAGE = st.session_state.page

# 사업장 미선택 시 스플래시
if not st.session_state.workplace_selected:
    page_splash()
elif PAGE == "home":    page_home()
elif PAGE == "helmet_type":  page_ppe_type("helmet")
elif PAGE == "shoes_type":   page_ppe_type("shoes")
elif PAGE == "harness_type": page_ppe_type("harness")
elif PAGE == "mask_type":    page_ppe_type("mask")
elif PAGE == "helmet":  render_ppe_detail("helmet")
elif PAGE == "shoes":   render_ppe_detail("shoes")
elif PAGE == "harness": render_ppe_detail("harness")
elif PAGE == "mask":    page_mask()
elif PAGE == "escrow":  page_escrow()
elif PAGE == "esg":     page_esg()
elif PAGE == "kakao":   page_kakao()
else:
    st.session_state.page = "home"
    st.rerun()
