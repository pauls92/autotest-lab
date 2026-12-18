"""QAエンジニアとは（一般論のスライドPDF）。

実行: python build.py  → 同じフォルダに qa_engineer.pdf を出力
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from slidekit import (Deck, st, W, H, M, INK, INK2, INK3, CYAN, CYAN_S, MAG, MAG_S,  # noqa: E402
                      GRN, GRN_S, YEL, YEL_S, BG, PAPER, LINE)
from reportlab.platypus import Paragraph  # noqa: E402
import icons  # noqa: E402

OUT = os.path.join(HERE, "qa_engineer.pdf")
FOOT = "autotest-lab ・ QAエンジニアとは 一般論のまとめ（2026-12）"
TOTAL = 16
CW = W - 2 * M
JPF = "HeiseiKakuGo-W5"

d = Deck(OUT, "QAエンジニアとは", FOOT, TOTAL)
c = d.c

AI_C, AI_S = CYAN, CYAN_S
HU_C, HU_S = MAG, MAG_S


def text(x, y, s, size=10, color=INK, align="l"):
    c.setFont(JPF, size); c.setFillColor(color)
    {"l": c.drawString, "c": c.drawCentredString, "r": c.drawRightString}[align](x, y, s)


def label_box(x, ytop, w, h, s, fill, size=11.5, color=INK, accent=None):
    d.box(x, ytop, w, h, fill=fill, accent=accent)
    p = Paragraph(s, st(size, color, align=1))
    _, ph = p.wrap(w - 16, 1000)
    p.drawOn(c, x + 8, ytop - (h - ph) / 2 - ph)


def num(cx, cy, n, color=INK, r=11):
    c.setFillColor(color); c.circle(cx, cy, r, fill=1, stroke=0)
    text(cx, cy - 4, str(n), 11, PAPER, "c")


def ai_badge(cx, cy, r=13):
    c.setFillColor(AI_C); c.circle(cx, cy, r, fill=1, stroke=0)
    text(cx, cy - 4, "AI", 11, PAPER, "c")


def human_badge(cx, cy, r=13, color=HU_C):
    c.setFillColor(color); c.circle(cx, cy, r, fill=1, stroke=0)
    icons.draw(c, "person", cx, cy, r * 1.3, PAPER)


def band(ybot, h, s, size=13):
    c.setFillColor(INK); c.rect(M, ybot, CW, h, fill=1, stroke=0)
    text(W / 2, ybot + h / 2 - size / 2 + 2, s, size, PAPER, "c")


# 1. 表紙
d.cover("autotest-lab ・ 一般論",
        "QAエンジニアとは",
        "何ができれば「QAエンジニア」と言えるか",
        "QAエンジニアの定義、できること、必要なスキル、成果物、レベルの目安を一般論で整理する。"
        "AIエージェントが開発を進める時代の役割も扱う。",
        ["公開情報と一般的な業界の慣行にもとづく一般論。",
         "関連資料：notes/agentic_sdlc_test_roles（Agentic SDLC時代のテストチームの役割）"])

# 2. 一般的な定義と、目指す姿
y = d.slide("一般的な定義と、私たちが目指す姿を分けて考える", "定義")
hw = (CW - 60) / 2
for i, (t, sub, b, col, fill) in enumerate([
        ("一般的な定義", "公式に決まった1つの定義は見当たらない",
         "開発の工程全体に関わり、ソフトウェアの品質を保証する技術者。<br/>仕事の範囲は会社によって違い、テストエンジニアとほぼ同じ意味で使われることもある。",
         INK3, BG),
        ("私たちが目指す姿", "一般的な定義に、一歩踏み込んで足したもの",
         "リスクを見極め、どこまで確かめれば出してよいかを決め、その根拠を示せる人。<br/>要件から受け入れまでを一本通して見る。",
         HU_C, HU_S)]):
    x = M + i * (hw + 60)
    d.box(x, y - 4, hw, 122, fill=fill, accent=col)
    human_badge(x + 34, y - 34, 16, col)
    text(x + 60, y - 31, t, 15, INK)
    text(x + 60, y - 47, sub, 9.5, INK3 if i == 0 else HU_C)
    d.para(b, x + 20, y - 62, hw - 36, st(11, INK2))
d.arrow(M + hw + 10, y - 65, M + hw + 50, y - 65, color=HU_C)
text(M + hw + 30, y - 56, "足す", 10, HU_C, "c")
rows = [["観点", "一般的にいわれること", "私たちが目指す姿で足すこと"],
        ["関わる工程", "開発の工程全体に関わる", "段階をまたいで、テストの漏れと重複をなくす"],
        ["技術の理解", "テストの技法、自動化の知識", "単体テストを読み、何を確かめているかを設計者に問える"],
        ["テストの量", "計画を立て、設計し、実行する", "リスクと単体テストの厚さから、根拠を持って決める"],
        ["AIとの関わり", "まだ定まっていない", "AIが書いたテストが本物かを保証する"]]
h = d.table(rows, M, y - 142, [120, 300, 444], size=11)
by = y - 142 - h - 12
d.box(M, by, CW, 40, fill=YEL_S, accent=YEL)
d.para("<b>この資料の読み方</b>：一般的な内容が中心 → 3・5・11・12ページ　／　目指す姿 → 4・6〜10・13・14ページ",
       M + 20, by - 12, CW - 40, st(11, INK))
text(M, by - 56, "参考：ASQ「Quality Assurance vs Quality Control」、TechTarget「quality assurance」、doda 職種図鑑、Robert Half、CodeZine（2026-12の検索結果の要約による）", 8.5, INK3)
d.end()

# 3. テスターとQAエンジニアの違い
y = d.slide("テスターとQAエンジニア：「見つける」から「作り込み、判断する」へ", "違い")
hw = (CW - 60) / 2
for i, (title, sub, col, fill, ic) in enumerate([
        ("テスター", "できたものを確かめ、不具合を見つける", INK3, BG, "magnify"),
        ("QAエンジニア", "品質を作り込む仕組みを持ち、出してよいかの判断材料を出す", HU_C, HU_S, "screencheck")]):
    x = M + i * (hw + 60)
    d.box(x, y - 4, hw, 70, fill=fill, accent=col)
    human_badge(x + 34, y - 39, 17, col)
    text(x + 62, y - 32, title, 15, INK)
    text(x + 62, y - 52, sub, 10, INK2)
    icons.draw(c, ic, x + hw - 30, y - 39, 30, col)
d.arrow(M + hw + 10, y - 39, M + hw + 50, y - 39, color=HU_C)
rows = [["観点", "テスター", "QAエンジニア"],
        ["主な目的", "不具合を見つける", "不具合を作らない仕組みを作り、品質の根拠を示す"],
        ["関わる工程", "テストの工程", "要件の段階から、リリース後の運用まで"],
        ["主な問い", "手順どおりに動くか", "何が一番危ないか。どこまで確かめれば十分か"],
        ["成果", "テストの結果、不具合の報告", "テストの方針、リスクの評価、品質の説明、改善の提案"],
        ["考え方", "検出（できたものを確かめる）", "予防と検出の両方（作る段階から関わる）"]]
h = d.table(rows, M, y - 92, [130, 300, 434], size=10.5)
by = y - 92 - h - 14
d.box(M, by, CW, 50, fill=YEL_S, accent=YEL)
d.para("<b>上下ではなく、範囲の違い。</b>QAエンジニアはテストの力を土台にして、品質保証（QA：作り込みと予防）と"
       "品質管理（QC：できたものの確認）の両方を担う。テストを実施する力は、QAエンジニアにも欠かせない。",
       M + 20, by - 10, CW - 40, st(10.5, INK))
d.end()

# 4. 定義と5つのできること
y = d.slide("目指す姿を一言でいうと、そして5つの「できること」", "目指す姿")
d.box(M, y - 4, CW, 56, fill=INK)
text(W / 2, y - 27, "製品のリスクを見極め、どこまで確かめれば出してよいかを決め、", 15, PAPER, "c")
text(W / 2, y - 47, "その根拠を示せる人。そして、品質を上げる仕組みを開発に組み込める人。", 15, PAPER, "c")
cards = [
    ("grid", "リスクで方針を決める", "どこが危ないかを見極め、テストの方針・範囲・強弱を決める（テスト戦略）"),
    ("doc", "上流で問題を見つける", "要件や仕様のあいまいさ・抜け・矛盾を、作る前に指摘する"),
    ("screencheck", "テストを設計し回す", "技法で効果的なテストを設計し、実行し、自動化する"),
    ("chart", "品質を根拠で示す", "結果とリスクを数字と言葉で説明し、出荷の判断材料を出す"),
    ("wrench", "仕組みを改善する", "不具合の傾向から原因を探り、開発の進め方やテストを直す"),
]
cw5 = (CW - 4 * 12) / 5; ch = 250; cy0 = y - 78
for i, (ic, t, b) in enumerate(cards):
    x = M + i * (cw5 + 12)
    d.box(x, cy0, cw5, ch, fill=HU_S if i in (0, 3) else BG, accent=HU_C if i in (0, 3) else INK3)
    num(x + 24, cy0 - 22, i + 1, HU_C if i in (0, 3) else INK)
    icons.draw(c, ic, x + cw5 / 2 + 4, cy0 - 74, 52, HU_C if i in (0, 3) else INK2)
    p = Paragraph(t, st(12.5, INK, align=1)); _, ph = p.wrap(cw5 - 20, 100)
    p.drawOn(c, x + 12, cy0 - 120 - ph)
    d.para(b, x + 16, cy0 - 150, cw5 - 26, st(10, INK2))
text(M, cy0 - ch - 18, "濃い色の1と4が、テスターとの一番大きな違い。「何を確かめるかを決める」と「出してよいかを説明する」。", 9.5, INK3)
d.end()

# 5. 工程ごとの仕事
y = d.slide("工程ごとの仕事：要件の段階から関わる（シフトレフト）", "工程")
phases = [
    ("doc", "要件", "受け入れ基準を一緒に決める。あいまいさを指摘する"),
    ("grid", "設計", "リスクを分析する。テストしやすさ（ID・ログ）を求める"),
    ("source", "実装", "単体テストの方針を示す。自動テストの土台を用意する"),
    ("screencheck", "テスト", "テストを設計・実行・自動化する。探索的テストを行う"),
    ("chart", "リリース", "品質の根拠をまとめ、出荷の判断材料を出す"),
    ("magnify", "運用", "市場の不具合を分析し、テストと工程を改善する"),
]
pw = (CW - 5 * 14) / 6
for i, (ic, ph_, b) in enumerate(phases):
    x = M + i * (pw + 14); cx = x + pw / 2
    c.setFillColor(HU_S if i < 2 else BG); c.circle(cx, y - 40, 30, fill=1, stroke=0)
    icons.draw(c, ic, cx, y - 40, 34, HU_C if i < 2 else INK2)
    if i < 5:
        d.arrow(cx + 36, y - 40, cx + pw + 14 - 36, y - 40)
    text(cx, y - 92, ph_, 13, INK, "c")
    d.box(x, y - 104, pw, 92, fill=HU_S if i < 2 else BG, accent=HU_C if i < 2 else INK3)
    d.para(b, x + 12, y - 114, pw - 18, st(10, INK2))
# 直すコストの概念図
gy = y - 228; base = gy - 112
text(M, gy, "不具合を直すコスト（概念図）：見つかるのが後の工程ほど大きくなる", 10.5, INK2)
for i in range(6):
    x = M + i * (pw + 14) + pw / 2 - 22
    hgt = [10, 18, 30, 48, 72, 96][i]
    c.setFillColor(HU_C if i < 2 else LINE); c.rect(x, base, 44, hgt, fill=1, stroke=0)
c.setStrokeColor(INK3); c.setLineWidth(1); c.line(M, base, M + CW, base)
text(M + (pw + 14) + pw / 2 + 30, base + 12, "← ここなら安い", 10, HU_C)
d.end()

# 6. V字を一本通す
y = d.slide("QAエンジニアの核心：要件定義から受け入れテストまでを一本通す", "核心")
nw, nh = 112, 30
left = ["要件定義", "基本設計", "詳細設計", "実装"]
right = ["受け入れテスト", "総合テスト", "結合テスト", "単体テスト"]
VX = M + 10; VW = 560
pos = []
for r in range(4):
    yt = y - 8 - r * 46
    lx = VX + r * 52; rx = VX + VW - nw - r * 52
    if r == 3:
        lx = VX + VW / 2 - nw - 8; rx = VX + VW / 2 + 8
    label_box(lx, yt, nw, nh, left[r], BG, size=10.5, accent=INK3)
    label_box(rx, yt, nw, nh, right[r], BG, size=10.5, accent=INK3)
    pos.append((lx, rx, yt))
    c.setStrokeColor(LINE); c.setDash(3, 3); c.setLineWidth(1)
    if r < 3:
        c.line(lx + nw + 4, yt - nh / 2, rx - 4, yt - nh / 2)
    c.setDash()
for r in range(3):
    lx, rx, yt = pos[r]; lx2, rx2, yt2 = pos[r + 1]
    d.arrow(lx + 30, yt - nh - 2, lx2 + 30, yt2 + 2)
    d.arrow(rx2 + nw - 30, yt2 + 2, rx + nw - 30, yt - nh - 2)
text(VX + VW / 2, y - 26, "確かめる", 9, INK3, "c")
# 担当の帯
gy = y - 212
text(M, gy + 4, "これまで（段階ごとに分かれる）", 10, INK2)
c.setFillColor(LINE); c.roundRect(VX, gy - 26, 300, 20, 4, fill=1, stroke=0)
text(VX + 150, gy - 20, "設計者：要件定義〜実装・単体テスト", 9.5, INK, "c")
c.setFillColor(LINE); c.roundRect(VX + VW - 230, gy - 26, 230, 20, 4, fill=1, stroke=0)
text(VX + VW - 115, gy - 20, "テストチーム：総合テストから", 9.5, INK, "c")
text(M, gy - 50, "QAエンジニア（一本通す）", 10, HU_C)
c.setFillColor(HU_C); c.roundRect(VX, gy - 80, VW, 24, 4, fill=1, stroke=0)
text(VX + VW / 2, gy - 73, "要件定義から受け入れテストまで、品質に一貫して責任を持つ", 11, PAPER, "c")
# 右の要点
RX = M + VW + 40; RW = W - M - RX
pts = [("上流", "要件と受け入れ基準を一緒に決める。設計をレビューする"),
       ("中流", "設計者の単体テスト・結合テストが、何を確かめているかを知る"),
       ("下流", "総合・受け入れは、そこでしか確かめられないことに集中する"),
       ("全体", "段階をまたいで、漏れと重複をなくす（次のページ）")]
for k, (h_, b) in enumerate(pts):
    yt = y - 4 - k * 72
    d.box(RX, yt, RW, 64, fill=HU_S if k == 3 else BG, accent=HU_C if k == 3 else INK3)
    text(RX + 16, yt - 20, h_, 12, HU_C if k == 3 else INK)
    d.para(b, RX + 16, yt - 28, RW - 28, st(10, INK2))
band(y - 344, 36, "テストを段階ごとではなく、要件から受け入れまでの1本の線で見る。", 12.5)
d.end()

# 7. 漏れと重複をなくす
y = d.slide("段階をまたいで、漏れと重複をなくす：観点 × テストの段階の表", "核心")
rows = [["テストの観点（例）", "単体", "結合", "総合", "受け入れ", "QAエンジニアの判断"],
        ["入力値の境界（上限・下限）", "●", "", "○", "", "単体で確認済み。総合は代表値だけにする"],
        ["機能間のデータの受け渡し", "", "●", "", "", "結合で確認済み。総合では見ない"],
        ["通信の切断と復帰", "", "○", "●", "", "実際の環境が要るので総合で見る"],
        ["長時間の動作・負荷", "", "", "●", "", "総合でしか確かめられない"],
        ["利用者の業務の流れ", "", "", "○", "●", "受け入れ基準と合わせて確かめる"],
        ["エラー表示の文言", "●", "", "●", "", "重複：単体に寄せ、総合は画面で一部だけ"],
        ["同時に操作したとき", "", "", "", "", "漏れ：どこにも無い。結合か総合に足す"]]
h = d.table(rows, M, y - 4, [196, 56, 56, 56, 70, 430], size=10.5,
            styles=[("BACKGROUND", (0, 6), (-1, 7), MAG_S), ("ALIGN", (1, 0), (4, -1), "CENTER")])
text(M, y - 4 - h - 14, "●＝主に確かめる段階　○＝一部を確かめる段階。表は考え方の例。", 9, INK3)
ay = y - 4 - h - 30
text(M, ay - 4, "この表を作るための行動", 12, INK)
acts = [("source", "単体テストを読む", "単体テストのコードと、カバレッジの報告を読む"),
        ("server", "構成を知る", "システム構成図とインターフェースの仕様を理解する"),
        ("doc", "結合テストに入る", "結合テストの仕様をレビューし、外す観点を合意する"),
        ("magnify", "根拠を確かめてから削る", "結合の結果やカバレッジを見てから、総合から外す")]
aw = (CW - 3 * 12) / 4
for k, (ic, t, b) in enumerate(acts):
    x = M + k * (aw + 12); yt = ay - 14
    d.box(x, yt, aw, 74, fill=BG, accent=HU_C if k == 3 else INK3)
    icons.draw(c, ic, x + 24, yt - 20, 22, HU_C if k == 3 else INK2)
    text(x + 42, yt - 25, t, 11, INK)
    d.para(b, x + 14, yt - 38, aw - 24, st(9.5, INK2))
d.end()

# 8. コードを読む力は必要か
y = d.slide("QAエンジニアにコードの力は要るか：「書く」は不要、「読んで問う」は必要", "論点")
hw = (CW - 20) / 2; bh = 112
d.box(M, y - 4, hw, bh, fill=BG, accent=INK3)
human_badge(M + 30, y - 28, 13, INK3)
text(M + 52, y - 33, "よくある意見：「設計者に聞けばよい」", 12.5, INK)
for k, s_ in enumerate(["半分は正しい。細かい中身は設計者が一番詳しい",
                        "設計と評価が一つのチームなら、聞く相手は近くにいる",
                        "製品のコードを書く力までは、QAエンジニアに要らない"]):
    text(M + 24, y - 58 - k * 20, "・" + s_, 10, INK2)
x2 = M + hw + 20
d.box(x2, y - 4, hw, bh, fill=HU_S, accent=HU_C)
human_badge(x2 + 30, y - 28, 13)
text(x2 + 52, y - 33, "それだけでは足りない理由", 12.5, INK)
for k, s_ in enumerate(["何を聞くべきか分からないと、「見ています」を鵜呑みにするだけ",
                        "「総合テストから外す」判断の説明責任は、QAエンジニアにある",
                        "毎回の説明に頼ると、設計者の時間が取れず続かない"]):
    text(x2 + 24, y - 58 - k * 20, "・" + s_, 10, INK2)
# コードの力の段階
ly = y - bh - 22
text(M, ly, "コードの力の段階", 12, INK)
steps = [("読めない", "設計者の説明を、そのまま受け取るしかない", BG, INK3),
         ("テストを読める", "テストの名前と判定の行から、何を確かめているかを言える", HU_S, HU_C),
         ("差分を読める", "変更の差分とカバレッジから影響範囲を見て、質問できる", HU_S, HU_C),
         ("テストを書ける", "簡単なテストを自分で書いて足せる（あると強い）", BG, INK3)]
sw4 = (CW - 3 * 10) / 4; base = ly - 158
for k, (t, b, fill, col) in enumerate(steps):
    x = M + k * (sw4 + 10); hgt = 84 + k * 18; top = base + hgt
    d.box(x, top, sw4, hgt, fill=fill, accent=col)
    num(x + 24, top - 20, k + 1, col, 10)
    text(x + 42, top - 25, t, 12, INK)
    d.para(b, x + 16, top - 38, sw4 - 26, st(9.5, INK2))
mx = M + (sw4 + 10); mw = 2 * sw4 + 10
c.setFillColor(HU_C); c.roundRect(mx + mw / 2 - 90, base + 84 + 36 + 10, 180, 20, 10, fill=1, stroke=0)
text(mx + mw / 2, base + 84 + 36 + 16, "QAエンジニアの目安は2〜3", 10, PAPER, "c")
# 差を埋める工夫
gy = base - 14
text(M, gy - 10, "差を埋める工夫", 11, INK)
tips = ["AIに「このテストは何を確かめているか」を説明させる", "製品のコードより先に、テストのコードから読む",
        "設計者とペアで、単体テストをレビューする", "自分が担当する機能のコードで学ぶ"]
tx = M + 96
for k, t in enumerate(tips):
    r, col = divmod(k, 2)
    xx = tx + col * 384; yy = gy - 10 - r * 22
    if k == 0:
        ai_badge(xx + 8, yy + 4, 8)
    else:
        c.setFillColor(HU_C); c.circle(xx + 8, yy + 4, 3, fill=1, stroke=0)
    text(xx + 22, yy, t, 10, INK2)
d.end()

# 9. 読めると、自分で判断できる
y = d.slide("読めると、自分で判断できる：単体テストから総合テストの量を決める", "効果")
flow = [("source", "単体テストを読む", "テストの名前・判定の行・カバレッジを見る"),
        ("magnify", "厚さを見極める", "機能ごとに「厚い・薄い・無い」を分ける"),
        ("grid", "総合テストの量を決める", "薄いところほど、ブラックボックステストを厚くする"),
        ("chart", "根拠を持って合意する", "工数と理由を説明し、設計者と合意する")]
fw = (CW - 3 * 30) / 4
for k, (ic, t, b) in enumerate(flow):
    x = M + k * (fw + 30)
    d.box(x, y - 4, fw, 88, fill=HU_S if k == 3 else BG, accent=HU_C if k == 3 else INK3)
    num(x + 22, y - 24, k + 1, HU_C if k == 3 else INK, 10)
    text(x + 40, y - 29, t, 12, INK)
    d.para(b, x + 16, y - 46, fw - 26, st(10, INK2))
    if k < 3:
        d.arrow(x + fw + 4, y - 48, x + fw + 26, y - 48, color=HU_C)
# 機能ごとの例
ty = y - 112
text(M, ty, "例：機能ごとに、単体テストの厚さから総合テストの厚さを決める", 11, INK)
hx = [M, M + 150, M + 400, M + 640]
text(hx[1], ty - 22, "単体テストの厚さ", 9.5, INK3)
text(hx[2], ty - 22, "総合テストの厚さ", 9.5, INK3)
text(hx[3], ty - 22, "QAエンジニアの判断", 9.5, INK3)
ex = [("機能A", 200, 50, "代表的な確認だけにする"),
      ("機能B", 100, 120, "境界と異常系を総合でも見る"),
      ("機能C", 0, 200, "総合を厚くし、単体テストの追加を設計者やAIに頼む")]
for k, (n, u, st_, j) in enumerate(ex):
    yy = ty - 50 - k * 34
    text(hx[0] + 6, yy, n, 11.5, INK)
    c.setFillColor(LINE); c.rect(hx[1], yy - 4, 200, 16, fill=1, stroke=0)
    if u:
        c.setFillColor(GRN); c.rect(hx[1], yy - 4, u, 16, fill=1, stroke=0)
    else:
        text(hx[1] + 8, yy, "無い", 9.5, INK3)
    d.arrow(hx[1] + 210, yy + 4, hx[2] - 10, yy + 4, color=INK3)
    c.setFillColor(LINE); c.rect(hx[2], yy - 4, 200, 16, fill=1, stroke=0)
    c.setFillColor(HU_C); c.rect(hx[2], yy - 4, st_, 16, fill=1, stroke=0)
    p_ = Paragraph(j, st(10, INK2)); _, ph = p_.wrap(W - M - hx[3], 60); p_.drawOn(c, hx[3], yy + 12 - ph)
# これまでとこれから
by = ty - 160
bw2 = (CW - 50) / 2
label_box(M, by, bw2, 50, "<b>これまで</b>：テストの量は、設計者の説明をもとに決めていた。<br/>なぜこの量なのか、もやもやが残る",
          BG, size=10.5, accent=INK3)
d.arrow(M + bw2 + 10, by - 25, M + bw2 + 40, by - 25, color=HU_C)
label_box(M + bw2 + 50, by, bw2, 50, "<b>これから</b>：自分で読んで、納得して量を決められる。<br/>設計者とは、根拠を持って話し合える",
          HU_S, size=10.5, accent=HU_C)
band(by - 96, 36, "分かると、自分で判断できる。判断できると、テストの仕事はもっと面白くなる。", 13)
d.end()

# 10. テストを疑う技術という強み
y = d.slide("QAエンジニアの強み：テストを疑う技術で、設計者と対等に話す", "強み")
pw = 360
for i, (t, sub, col, fill) in enumerate([
        ("設計者", "作る専門性：仕組みを考え、コードを書く", INK3, BG),
        ("QAエンジニア", "確かめる専門性：テストが本物かを見抜く", HU_C, HU_S)]):
    x = M if i == 0 else W - M - pw
    d.box(x, y - 4, pw, 78, fill=fill, accent=col)
    human_badge(x + 40, y - 43, 22, col)
    text(x + 76, y - 36, t, 15, INK)
    text(x + 76, y - 56, sub, 10.5, col if i else INK2)
mx = M + pw; mw = CW - 2 * pw
d.arrow(mx + 12, y - 36, mx + mw - 12, y - 36, color=HU_C)
d.arrow(mx + mw - 12, y - 50, mx + 12, y - 50, color=HU_C)
text(mx + mw / 2, y - 26, "対等", 13, HU_C, "c")
text(mx + mw / 2, y - 66, "違う専門性", 9.5, INK3, "c")
text(M, y - 104, "テストを疑う技術（コードが書けるだけでは身につきにくい）", 12.5, INK)
techs = [("bug", "わざと壊して確かめる", "コードに小さな誤りを入れ、テストが落ちるかを見る（ミューテーションテスト）"),
         ("golden", "見せない正解で採点する", "作った人やAIが知らない正解で、結果を確かめる"),
         ("screencheck", "判定の中身を読む", "判定が無い・常に通る・飛ばしたテストを見抜く"),
         ("clock", "安定して動くかを見る", "たまに落ちるテストの原因を探し、結果を信じられる状態にする")]
tw = (CW - 3 * 12) / 4; ty = y - 116
for k, (ic, t, b) in enumerate(techs):
    x = M + k * (tw + 12)
    d.box(x, ty, tw, 124, fill=HU_S if k < 2 else BG, accent=HU_C if k < 2 else INK3)
    icons.draw(c, ic, x + 28, ty - 26, 28, HU_C if k < 2 else INK2)
    p_ = Paragraph(t, st(12, INK)); _, ph = p_.wrap(tw - 60, 60); p_.drawOn(c, x + 50, ty - 17 - ph)
    d.para(b, x + 16, ty - 56, tw - 28, st(10, INK2))
band(ty - 186, 40, "AIがコードを書く時代に、価値が上がるのは「確かめる専門性」。", 13.5)
text(M, ty - 206, "根拠：AIの「テスト合格」の約4分の3が見かけだった実験（notes/agentic_sdlc_test_roles の9ページ、Google Cloud Blog 2026-12-12）。", 9, INK3)
d.end()

# 11. 必要なスキル
y = d.slide("必要なスキル：5つの領域と、土台になる「疑う力」", "スキル")
skills = [
    ("grid", "1. テストの技術", INK3, BG,
     "テスト技法（同値分割・境界値・デシジョンテーブル・状態遷移・組み合わせ）、探索的テスト、リスクにもとづくテスト"),
    ("source", "2. 技術の理解", INK3, BG,
     "製品の仕組み（構成・通信・データ）、ログの読み方、自動テストとCI、プログラミングの基礎"),
    ("person", "3. 利用者と業務の知識", INK3, BG,
     "利用者の使い方と使う環境、業界の規格や法令、他社の製品"),
    ("chart", "4. 伝える力", INK3, BG,
     "不具合を再現手順と影響で書く。品質を数字で説明する。開発や企画と交渉する"),
    (None, "5. AIを使いこなす力", AI_C, AI_S,
     "AIに意図と基準を書いて渡す。AIの出力を疑って確かめる。AIに任せる範囲を決める"),
]
sw = (CW - 2 * 14) / 3; sh = 150
for i, (ic, t, col, fill, b) in enumerate(skills):
    r, k = divmod(i, 3)
    x = M + k * (sw + 14); yt = y - 4 - r * (sh + 12)
    d.box(x, yt, sw, sh, fill=fill, accent=col)
    if ic:
        icons.draw(c, ic, x + 30, yt - 24, 26, INK2)
    else:
        ai_badge(x + 30, yt - 24, 13)
    text(x + 52, yt - 29, t, 13, INK)
    d.para(b, x + 18, yt - 54, sw - 32, st(11.5, INK2))
x = M + 2 * (sw + 14); yt = y - 4 - (sh + 12)
d.box(x, yt, sw, sh, fill=INK)
text(x + 20, yt - 30, "土台：疑う力", 14, PAPER)
d.para("仕様を疑う。結果を疑う。自分の思い込みを疑う。AIの「できました」も疑う。",
       x + 20, yt - 50, sw - 40, st(12, PAPER))
text(M, yt - sh - 20, "1は「テスト専門の技術」、2〜4は開発者や企画と同じ土俵で話すための力。5はこれから欠かせない力（14ページ）。", 9.5, INK3)
d.end()

# 12. 成果物
y = d.slide("成果物：テストの件数ではなく、「判断できる状態」を作る", "成果")
rows = [["成果物", "中身", "誰の、何に役立つか"],
        ["テストの方針（計画）", "何を、どこまで、どの順で確かめるか。範囲外も明記", "チーム全員：やること・やらないことがそろう"],
        ["リスクの評価", "機能ごとの「起きやすさ × 影響の大きさ」", "企画・開発：どこに力を入れるかを決める"],
        ["テストの設計", "テストの観点とケース。技法と根拠つき", "後任・AI：同じ考え方で増やせる"],
        ["自動テストと実行の仕組み", "回し続けられるテストと、証拠を残す仕組み", "開発：変更のたびにすぐ確かめられる"],
        ["不具合の報告", "再現手順・期待値・実際・影響・証拠", "開発：すぐ直せる。企画：優先度を決められる"],
        ["品質の報告", "結果・残っているリスク・推奨（出す／条件つき／出さない）", "責任者：出荷を判断できる"],
        ["振り返りと改善の提案", "不具合の傾向と、上流での防ぎ方", "組織：次の製品で同じ失敗をしない"]]
h = d.table(rows, M, y - 4, [200, 364, 300], size=11.5)
by = y - 4 - h - 16
d.box(M, by, CW, 48, fill=HU_S, accent=HU_C)
d.para("<b>一番大事なのは「品質の報告」。</b>「何件テストして何件通った」ではなく、「何が確かめられて、何のリスクが残っていて、"
       "だから出してよいか」を説明できること。", M + 20, by - 10, CW - 40, st(10.5, INK))
d.end()

# 13. レベルの目安
y = d.slide("「QAエンジニアと言える」目安：4つの段階", "基準")
levels = [
    ("L1", "テストを実施できる", INK3, BG,
     ["手順どおりに正確に実施する", "再現手順と証拠のある不具合報告を書く", "自動テストを動かし、結果を読む"]),
    ("L2", "テストを設計できる", INK3, BG,
     ["技法を使ってケースを設計する", "仕様のあいまいさや矛盾を指摘する", "自動テストを書いて直す"]),
    ("L3", "QAエンジニア", HU_C, HU_S,
     ["リスクで方針・範囲・強弱を決める", "品質を根拠で説明し、出荷の判断材料を出す",
      "要件から受け入れまで一本通し、段階間の漏れと重複をなくす", "自動化とAIの使い方を決める"]),
    ("L4", "QAリード", HU_C, PAPER,
     ["組織の品質の指標と進め方を設計する", "製品をまたいで改善を進める", "人を育てる"]),
]
lw = (CW - 3 * 12) / 4; base = 120
for i, (lv, name, col, fill, acts) in enumerate(levels):
    x = M + i * (lw + 12); hgt = 190 + i * 32; top = base + hgt
    d.box(x, top, lw, hgt, fill=fill, accent=col)
    if i == 3:
        c.setStrokeColor(HU_C); c.setLineWidth(1.2); c.rect(x, base, lw, hgt, fill=0, stroke=1)
    text(x + 18, top - 28, lv, 18, col)
    text(x + 56, top - 27, name, 13, INK)
    yy = top - 48
    for a in acts:
        p = Paragraph("・" + a, st(10, INK2)); _, ph = p.wrap(lw - 30, 100)
        p.drawOn(c, x + 16, yy - ph); yy -= ph + 6
x3 = M + 2 * (lw + 12)
c.setFillColor(HU_C); c.roundRect(x3 + lw / 2 - 74, base + 190 + 64 + 8, 148, 22, 11, fill=1, stroke=0)
text(x3 + lw / 2, base + 190 + 64 + 15, "ここからQAエンジニア", 10.5, PAPER, "c")
d.box(M, base - 10, CW, 58, fill=YEL_S, accent=YEL)
d.para("<b>判定は年数ではなく成果物で。</b>例：自分で作ったテストの方針とリスクの評価を、開発や責任者に説明できるか。"
       "外部の物差しとして、ISTQB（日本はJSTQB）の資格の段階（Foundation、Advancedのテストアナリスト・テストマネージャー）が使える。",
       M + 20, base - 20, CW - 40, st(10, INK))
d.end()

# 14. Agentic SDLCの中のQAエンジニア
y = d.slide("Agentic SDLCの中のQAエンジニア：量はAI、判断と保証は人", "これから")
cw2 = (CW - 60) / 2; ch2 = 176
d.box(M, y - 4, cw2, ch2, fill=AI_S, accent=AI_C)
ai_badge(M + 30, y - 30, 14)
text(M + 54, y - 35, "AIエージェントが担う（量）", 13.5, INK)
for k, s in enumerate(["仕様からテストのケースを作る", "自動テストのスクリプトを書いて直す",
                       "テストを回し、結果を一次分析する", "不具合の報告の下書きを作る"]):
    text(M + 26, y - 66 - k * 26, "・" + s, 11, INK2)
x2 = M + cw2 + 60
d.box(x2, y - 4, cw2, ch2, fill=HU_S, accent=HU_C)
human_badge(x2 + 30, y - 30, 14)
text(x2 + 54, y - 35, "QAエンジニアが担う（判断と保証）", 13.5, INK)
for k, s in enumerate(["意図と受け入れ基準を明確にして、AIに渡す", "リスクでテストの強弱を決める",
                       "AIが書いたテストが本物かを保証する", "証拠の取り方と共通の仕組みを決める",
                       "出してよいかを判断し、説明する"]):
    num(x2 + 32, y - 62 - k * 24, k + 1, HU_C, 8)
    text(x2 + 48, y - 66 - k * 24, s, 11, INK2)
d.arrow(M + cw2 + 8, y - 92, x2 - 8, y - 92, color=HU_C)
text(M + cw2 + 30, y - 84, "確かめる", 8.5, HU_C, "c")
# 変わるスキル
sy = y - ch2 - 22
text(M, sy, "重みが移るスキル", 12, INK)
shifts = [("手順どおり実施", "意図と基準を書いて渡す"),
          ("件数をこなす", "リスクで強弱を決める"),
          ("結果を報告する", "AIの報告を証拠で確かめる")]
for k, (a, b) in enumerate(shifts):
    x = M + k * (CW / 3)
    yy = sy - 34
    label_box(x, yy + 14, 110, 30, a, BG, size=9.5, color=INK2)
    d.arrow(x + 113, yy - 1, x + 131, yy - 1, color=HU_C)
    label_box(x + 134, yy + 14, 146, 30, b, HU_S, size=9.5)
band(y - ch2 - 142, 40, "テストを書いて回す人から、何を確かめるかを決め、AIのテストが本物かを保証し、出してよいかを判断する人へ。", 12)
text(M, y - ch2 - 160, "3〜5の詳しい仕組みは notes/agentic_sdlc_test_roles の8〜11ページ（テストの質の保証、実験の根拠、共通の薄い層）。", 9, INK3)
d.end()

# 15. 定義の作り方
y = d.slide("自分たちの「QAエンジニア」の定義を作る手順", "進め方")
steps = [("棚卸し", "いまの仕事と成果物を書き出す"),
         ("段階を書く", "L1〜L4の行動を自分たちの言葉で書く"),
         ("成果物で確かめる", "段階ごとに「これを作って説明できる」を決める"),
         ("育て方を決める", "研修・資格・ペア作業・実案件（次のページ）"),
         ("見直す", "半年ごとに、AIの変化に合わせて直す")]
sw5 = (CW - 4 * 10) / 5
for i, (t, b) in enumerate(steps):
    x = M + i * (sw5 + 10)
    col = HU_C if i == 1 else INK
    c.setFillColor(HU_S if i == 1 else BG)
    pts = [(x, y - 4), (x + sw5 - 14, y - 4), (x + sw5 + 4, y - 34), (x + sw5 - 14, y - 64), (x, y - 64), (x + 16, y - 34)]
    pth = c.beginPath(); pth.moveTo(*pts[0])
    for p_ in pts[1:]:
        pth.lineTo(*p_)
    pth.close(); c.drawPath(pth, fill=1, stroke=0)
    num(x + 34, y - 34, i + 1, col, 11)
    text(x + 52, y - 39, t, 12, INK)
    d.para(b, x + 6, y - 76, sw5 - 12, st(10, INK2))
ey = y - 140
text(M, ey, "段階は「観察できる行動」で書く", 13, INK)
rows = [["あいまいな書き方", "観察できる書き方"],
        ["品質への意識が高い", "機能ごとのリスクを評価し、テストの強弱を説明できる"],
        ["テストに詳しい", "境界値と状態遷移を使ってケースを設計し、その根拠を書ける"],
        ["AIを使いこなせる", "AIが書いたテストに、わざと壊したビルドを当てて、落ちることを確かめられる"],
        ["上流から関われる", "仕様のレビューで、受け入れ基準の抜けを指摘し、反映させた"]]
d.table(rows, M, ey - 14, [260, 604], size=12)
d.end()

# 16. スキルの身につけ方
y = d.slide("QAエンジニアへの育ち方：仕事の中で学ぶのが一番の近道", "育成")
text(M, y - 8, "学びの割合の目安（70:20:10の考え方）", 11, INK2)
bx = M + 260; bwid = CW - 260
for frac, col, lab in [(0.7, HU_C, "70% 仕事で"), (0.2, AI_C, "20% 人から"), (0.1, INK3, "10% 研修")]:
    w_ = bwid * frac
    c.setFillColor(col); c.rect(bx, y - 14, w_ - 2, 18, fill=1, stroke=0)
    text(bx + w_ / 2, y - 9, lab, 9.5, PAPER, "c"); bx += w_
cols = [("仕事の中で学ぶ", HU_C, HU_S, "screencheck",
         ["設計者と同じチームで、単体テストのレビューに同席する", "仕様のレビューに入り、受け入れ基準を一緒に書く",
          "小さな機能で「観点 × 段階の表」を自分で作ってみる", "見つけた不具合の原因を、設計者と一緒に追う"]),
        ("人から学ぶ", AI_C, AI_S, "person",
         ["設計者とペアで、テストのコードを読み合わせる（週1回30分など）", "先輩とテストの方針を一緒に作る",
          "AIを家庭教師にする：コードやテストの意味を何度でも聞ける", "設計者にはテスト技法を教え返す。学び合いにする"]),
        ("研修・独学で学ぶ", INK3, BG, "doc",
         ["JSTQBのFoundation → Advanced（テストアナリスト）", "テスト技法の本を1冊、実務の題材で練習する",
          "プログラミングの基礎（Pythonの入門など）", "システム構成とネットワークの基礎"])]
cw3 = (CW - 2 * 14) / 3; ch3 = 196; cy = y - 34
for k, (t, col, fill, ic, items) in enumerate(cols):
    x = M + k * (cw3 + 14)
    d.box(x, cy, cw3, ch3, fill=fill, accent=col)
    if ic == "person":
        human_badge(x + 26, cy - 22, 12, col)
    else:
        icons.draw(c, ic, x + 26, cy - 22, 24, col)
    text(x + 46, cy - 27, t, 13, INK)
    yy = cy - 46
    for it in items:
        p_ = Paragraph("・" + it, st(10, INK2)); _, ph = p_.wrap(cw3 - 30, 100)
        p_.drawOn(c, x + 16, yy - ph); yy -= ph + 7
# 最初の3か月の例
sy = cy - ch3 - 14
text(M, sy - 8, "始め方の例（最初の3か月）", 11.5, INK)
months = [("1か月目", "担当機能の単体テストを、AIと設計者に聞きながら読む"),
          ("2か月目", "その機能の「観点 × 段階の表」を作り、設計者と見直す"),
          ("3か月目", "表をもとに総合テストの量を決め、チームに説明する")]
mw = (CW - 2 * 26) / 3
for k, (m_, b) in enumerate(months):
    x = M + k * (mw + 26)
    label_box(x, sy - 18, mw, 50, "<b>" + m_ + "</b>：" + b, HU_S if k == 2 else BG, size=10,
              accent=HU_C if k == 2 else INK3)
    if k < 2:
        d.arrow(x + mw + 4, sy - 43, x + mw + 22, sy - 43, color=HU_C)
text(M, sy - 92, "コツ：学んだことをすぐ実務で使う場を用意する。できたことは成果物で認め、チームで共有する。", 10, HU_C)
d.end()

d.save()
print(OUT)
