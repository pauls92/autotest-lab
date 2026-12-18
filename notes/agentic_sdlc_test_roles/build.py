"""Agentic SDLC時代のテストチームの役割（一般論のスライドPDF）。

実行: python build.py  → 同じフォルダに agentic_sdlc_test_roles.pdf を出力
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from slidekit import (Deck, st, W, H, M, INK, INK2, INK3, CYAN, CYAN_S, MAG, MAG_S,  # noqa: E402
                      GRN, GRN_S, YEL, YEL_S, BG, PAPER, LINE)
from reportlab.platypus import Paragraph  # noqa: E402
import icons  # noqa: E402
import illustrations as il  # noqa: E402

OUT = os.path.join(HERE, "agentic_sdlc_test_roles.pdf")
FOOT = "autotest-lab ・ Agentic SDLC時代のテストチームの役割 一般論のまとめ（2026-12）"
TOTAL = 12
CW = W - 2 * M
JPF = "HeiseiKakuGo-W5"

d = Deck(OUT, "Agentic SDLC時代のテストチームの役割", FOOT, TOTAL)
c = d.c

AI_C, AI_S = CYAN, CYAN_S      # AIエージェント中心
HU_C, HU_S = MAG, MAG_S        # 人・テストチーム中心


def label_box(x, ytop, w, h, text, fill, size=11.5, color=INK, accent=None):
    d.box(x, ytop, w, h, fill=fill, accent=accent)
    p = Paragraph(text, st(size, color, align=1))
    _, ph = p.wrap(w - 16, 1000)
    p.drawOn(c, x + 8, ytop - (h - ph) / 2 - ph)


def text(x, y, s, size=10, color=INK, align="l"):
    c.setFont(JPF, size); c.setFillColor(color)
    {"l": c.drawString, "c": c.drawCentredString, "r": c.drawRightString}[align](x, y, s)


def chip(x, y, s, color, fill):
    w = len(s) * 10 + 16
    c.setFillColor(fill); c.setStrokeColor(color); c.setLineWidth(1)
    c.roundRect(x, y - 4, w, 18, 9, fill=1, stroke=1)
    text(x + w / 2, y + 1, s, 9.5, color, "c")
    return w


def ai_badge(cx, cy, r=13):
    c.setFillColor(AI_C); c.circle(cx, cy, r, fill=1, stroke=0)
    text(cx, cy - 4, "AI", 11, PAPER, "c")


def human_badge(cx, cy, r=13):
    c.setFillColor(HU_C); c.circle(cx, cy, r, fill=1, stroke=0)
    icons.draw(c, "person", cx, cy, r * 1.3, PAPER)


# 1. 表紙
d.cover("autotest-lab ・ 一般論",
        "Agentic SDLC時代の",
        "テストチームの役割",
        "AIエージェントが開発の大部分を進める時代に、テストチームは何を担うか。"
        "AIに任せる領域と、人が担う領域を整理する。",
        ["公開情報にもとづく一般論。参考文献は最後のページ。"])

# 2. Agentic SDLCとは
y = d.slide("Agentic SDLCとは：AIエージェントが工程をまとめて進める", "定義")
d.para("AIエージェントが、要件 → 設計 → 実装 → テスト → レビュー → リリースの大部分を自律的に進める開発の進め方。"
       "人は「意図を示す」「レビューする」「承認する」の要所で監督する。", M, y - 4, CW, st(12.5, INK))
bw = (CW - 30) / 2; by = y - 70
for i, (title, sub, fill, acc) in enumerate([
        ("従来のAI支援", "作業の主体は人。AIは補完やチャットで提案する", BG, INK3),
        ("Agentic", "人のレビュー地点のあいだで、エージェントが複数の手順をまとめて進める", AI_S, AI_C)]):
    x = M + i * (bw + 30)
    d.box(x, by, bw, 250, fill=fill, accent=acc)
    text(x + 20, by - 26, title, 16, INK)
    d.para(sub, x + 20, by - 40, bw - 40, st(11.5, INK2))
    ry = by - 150
    if i == 0:
        # 人が手を動かし、AIが横から提案
        for k in range(4):
            cx = x + 50 + k * 82
            human_badge(cx, ry)
            if k < 3:
                d.arrow(cx + 16, ry, cx + 64, ry)
            ai_badge(cx, ry + 44, 10)
            c.setStrokeColor(AI_C); c.setDash(2, 2); c.line(cx, ry + 34, cx, ry + 15); c.setDash()
        text(x + bw / 2, ry - 40, "毎回、人が受け取って次へ進める", 10, INK3, "c")
    else:
        human_badge(x + 40, ry)
        d.arrow(x + 56, ry, x + 80, ry)
        for k in range(4):
            cx = x + 100 + k * 50
            ai_badge(cx, ry, 12)
            if k < 3:
                d.arrow(cx + 13, ry, cx + 37, ry, color=AI_C)
        d.arrow(x + 263, ry, x + 290, ry)
        human_badge(x + 306, ry)
        text(x + 40, ry - 32, "意図", 10, HU_C, "c"); text(x + 306, ry - 32, "レビュー", 10, HU_C, "c")
        text(x + 175, ry - 32, "エージェントがまとめて進める", 10, AI_C, "c")
d.end()

# 3. テストがボトルネックになる
y = d.slide("開発が速くなるほど、テストがボトルネックになる", "背景")
# 左：広い開発の流れ → 狭いテストの口
c.setFillColor(AI_S); p = c.beginPath()
p.moveTo(M, y - 20); p.lineTo(M + 300, y - 20); p.lineTo(M + 420, y - 95); p.lineTo(M + 420, y - 145)
p.lineTo(M + 300, y - 220); p.lineTo(M, y - 220); p.close(); c.drawPath(p, fill=1, stroke=0)
for k in range(5):
    ai_badge(M + 40 + k * 56, y - 120, 14)
text(M + 150, y - 50, "AIエージェントの開発", 13, AI_C, "c")
text(M + 150, y - 195, "速く、たくさん作る", 11, INK2, "c")
label_box(M + 430, y - 80, 120, 80, "テスト", HU_S, size=16, accent=HU_C)
d.arrow(M + 552, y - 120, M + 590, y - 120, color=HU_C)
label_box(M + 596, y - 90, 70, 60, "リリース", BG, size=11)
pts = [("エージェントは、気づきにくい不具合を作り込むことがある", AI_C),
       ("人より速く、誤りを広げうる", AI_C),
       ("だから、Agentic SDLCではテストの重要度がむしろ増す", HU_C)]
for i, (s, col) in enumerate(pts):
    d.box(M, y - 240 - i * 40, CW, 32, fill=BG if i < 2 else HU_S, accent=col)
    text(M + 18, y - 240 - i * 40 - 21, s, 12, INK)
text(W - M, y - 240 - 2 * 40 - 21, "（Forrester）", 9.5, INK3, "r")
d.end()

# 4. 人とAIの役割分担（フロー）
y = d.slide("人とAIの役割分担", "フロー")
flow = [("意図・要件を決める", "何を作るか・受け入れ基準", "h"),
        ("設計・タスク分解", "オーケストレーターが計画", "a"),
        ("実装・単体テスト", "コード生成と自己修正", "a"),
        ("結合・API・画面テスト", "自動実行と失敗の解析", "a"),
        ("実機E2E・品質判断", "テストチームの主戦場", "h"),
        ("レビュー・リリース承認", "最終責任は人", "h")]
n = len(flow); gap = 18; sw = (CW - (n - 1) * gap) / n; sy = y - 60
for i, (t, s, who) in enumerate(flow):
    x = M + i * (sw + gap)
    fill, acc = (HU_S, HU_C) if who == "h" else (AI_S, AI_C)
    d.box(x, sy, sw, 190, fill=fill, accent=acc)
    (human_badge if who == "h" else ai_badge)(x + sw / 2 + 2, sy - 40, 20)
    d.para("<b>%s</b>" % t, x + 10, sy - 76, sw - 16, st(12, INK, align=1))
    d.para(s, x + 10, sy - 120, sw - 16, st(10.5, INK2, align=1))
    if i < n - 1:
        d.arrow(x + sw + 2, sy - 95, x + sw + gap - 2, sy - 95)
    if i == 4:
        c.setStrokeColor(HU_C); c.setLineWidth(2.5); c.roundRect(x - 5, sy - 195, sw + 10, 200, 6, fill=0, stroke=1)
# 凡例
ai_badge(M + 12, sy - 232, 10); text(M + 30, sy - 236, "AIエージェント中心", 10.5, AI_C)
human_badge(M + 182, sy - 232, 10); text(M + 200, sy - 236, "人・テストチーム中心", 10.5, HU_C)
d.box(M, sy - 256, CW, 46, fill=BG, accent=INK)
d.para("AIが「作る・回す」を担うほど、人は<b>入口（意図）</b>と<b>出口（実機での品質判断・承認）</b>に集中する。",
       M + 20, sy - 270, CW - 40, st(12.5, INK))
d.end()

# 5. AIエージェントだけでは難しいE2Eテスト（6分類）
y = d.slide("AIエージェントだけでは難しいE2Eテスト：6つの分類", "整理")
cats = [
    ("robot", "1. 物理操作が要るテスト", "auto", "部品・消耗品の交換、機構の異常からの復旧、パネルのボタン、電源断、USBの抜き差し",
     "AIエージェントはソフトの中でしか動けない"),
    ("outputcheck", "2. 出力物の品質判定", "auto", "色味、表示や出力のムラ・欠け、レイアウトの崩れ、位置のずれ",
     "画像比較はできても「お客様が許容できるか」の基準が暗黙知"),
    ("server", "3. 実運用環境の組み合わせ", "auto", "組織のネットワーク、認証（AD・LDAP）、各種サーバー、複数のOSとドライバ、セキュリティ設定",
     "再現すべき環境の情報がAIに渡っていない。環境も人が用意する"),
    ("person", "4. 使いやすさ・顧客視点", "human", "操作の分かりやすさ、手順の自然さ、アクセシビリティ、業務の流れとの相性",
     "「使いにくい」は仕様に書かれておらず、判定できない"),
    ("clock", "5. 長時間・信頼性・環境条件", "auto", "連続動作、耐久、温湿度、スリープ復帰の繰り返し、たまにしか起きない不具合",
     "実行は自動にできても、切り分けにハード・ファームの知識が要る"),
    ("magnify", "6. 探索的テストと合否の最終判断", "human", "仕様があいまいな箇所、過去の不具合の傾向から攻めるテスト、リリースの可否",
     "何が正しい動作か（テストオラクル）と、出荷の責任は人が持つ"),
]
cw3 = (CW - 2 * 16) / 3; ch = 152
for i, (ic, title, kind, ex, why) in enumerate(cats):
    r, col = divmod(i, 3)
    x = M + col * (cw3 + 16); yt = y - 2 - r * (ch + 12)
    acc, fill = (GRN, GRN_S) if kind == "auto" else (HU_C, HU_S)
    d.box(x, yt, cw3, ch, fill=fill, accent=acc)
    icons.draw(c, ic, x + 30, yt - 26, 30, acc)
    text(x + 52, yt - 24, title, 12.5, INK)
    chip(x + 52, yt - 46, "一部自動化可" if kind == "auto" else "人の判断が必須", acc, PAPER)
    h1 = d.para("例：" + ex, x + 16, yt - 62, cw3 - 28, st(9.5, INK2))
    d.para("<b>難しさ</b>：" + why, x + 16, yt - 68 - h1, cw3 - 28, st(9.5, INK))
text(M, y - 2 - 2 * (ch + 12) - 6, "一部自動化可＝人が仕組みを用意すれば自動にできる　／　人の判断が必須＝判断そのものが人の仕事",
     9.5, INK3)
d.end()

# 6. 必要なスキル・知見は3つ
y = d.slide("必要なスキル・知見は、3つに集約できる", "整理")
skills = [
    ("① 製品・顧客の知識", "出力物の合否基準、お客様の使い方、過去の不具合の傾向", "分類 2・3・4・6", "doc"),
    ("② 実機・環境をつくる力", "機構・ファームの知識、ロボット・治具、ネットワーク環境の構築", "分類 1・3・5", "wrench"),
    ("③ テストを設計し判断する力", "何をテストすべきか、何が正しいか、出荷してよいか", "分類 4・6（すべての土台）", "magnify"),
]
sw3 = (CW - 2 * 20) / 3
for i, (t, b, m, ic) in enumerate(skills):
    x = M + i * (sw3 + 20)
    d.box(x, y - 4, sw3, 170, fill=HU_S, accent=HU_C)
    icons.draw(c, ic, x + sw3 / 2, y - 40, 40, HU_C)
    text(x + sw3 / 2, y - 82, t, 13.5, INK, "c")
    d.para(b, x + 18, y - 96, sw3 - 34, st(10.5, INK2, align=1))
    text(x + sw3 / 2, y - 158, m, 9.5, HU_C, "c")
# 暗黙知 → 言語化 → AI・ロボット、人は判断
fy = y - 214
text(M, fy + 14, "①と②は、ベテランが暗黙知として持っていることが多い。方針：", 11.5, INK)
nodes = [("person", "ベテランの知見", HU_C), ("doc", "言語化する（基準・手順・観点）", INK2)]
fx = M + 20
icons.draw(c, "person", fx + 20, fy - 30, 34, HU_C); text(fx + 20, fy - 62, "ベテランの知見", 10, INK, "c")
d.arrow(fx + 52, fy - 30, fx + 110, fy - 30)
icons.draw(c, "doc", fx + 140, fy - 30, 34, INK2); text(fx + 140, fy - 62, "言語化する", 10, INK, "c")
d.arrow(fx + 172, fy - 30, fx + 230, fy - 30)
ai_badge(fx + 262, fy - 30, 16); icons.draw(c, "robot", fx + 310, fy - 30, 34, INK2)
text(fx + 286, fy - 62, "AI・ロボットに渡す", 10, INK, "c")
d.arrow(fx + 340, fy - 30, fx + 398, fy - 30)
human_badge(fx + 428, fy - 30, 16); text(fx + 428, fy - 62, "人は判断に集中する", 10, HU_C, "c")
d.end()

# 7. 品質に強弱をつける
y = d.slide("人の役割の核心：品質に強弱をつける（何をやらないかを決める）", "核心")
# 左：判断軸
d.box(M, y - 4, 330, 250, fill=BG, accent=INK)
text(M + 20, y - 28, "強弱をつける判断軸（案）", 13, INK)
axes = ["顧客への影響の大きさ（動かない、情報漏えい、業務停止など）",
        "発生のしやすさ（変更が入った箇所、過去に不具合が多い箇所）",
        "利用実態（主要なお客様の環境・使い方か、ほぼ使われない組み合わせか）",
        "自動テストですでに十分カバーされているか"]
yy = y - 48
for a in axes:
    hh = d.para("・" + a, M + 20, yy, 294, st(10.5, INK2))
    yy -= hh + 8
# 右：厚く・薄く・やらない
rx = M + 350; rw = CW - 350
bars = [("厚くする", 1.0, HU_C, HU_S, "人も入って深く確かめる"),
        ("薄くする", 0.78, AI_C, AI_S, "AIの自動テストに任せる"),
        ("やらない", 0.58, INK3, BG, "明示し、理由と残るリスクを記録し、関係者と合意する")]
for i, (t, ratio, col, fill, note) in enumerate(bars):
    by = y - 4 - i * 84
    d.box(rx, by, rw * ratio, 60, fill=fill, accent=col)
    text(rx + 18, by - 26, t, 14, col)
    d.para(note, rx + 18, by - 34, rw * ratio - 30, st(10, INK2))
d.box(M, y - 270, CW, 54, fill=INK)
text(W / 2, y - 302, "AIでテストの「量」は増やせる。人は品質の「強弱」を決める。", 16, PAPER, "c")
d.end()

# 8. AIが書いたテストを信じるには
y = d.slide("AIが書いたテストを信じるには：テストの質を保証する仕組み", "核心")
hw = (CW - 44) / 2
label_box(M, y - 4, hw, 58, "<b>これまで</b>：市販の自動テストツールを使う。<br/>実行とログの正しさは、ツールのベンダーが保証",
          BG, size=10.5, accent=INK3)
d.arrow(M + hw + 6, y - 33, M + hw + 38, y - 33, color=HU_C)
label_box(M + hw + 44, y - 4, hw, 58, "<b>これから</b>：OSSのライブラリ（Playwright、Appiumなど）＋AIのスクリプト。<br/>"
          "「実行された・正しく判定した」を自分たちで保証する", HU_S, size=10.5, accent=HU_C)
cards8 = [
    ("bug", "1. わざと壊して、落ちるか確かめる",
     "対象に小さな不具合を自動で入れ、テストが失敗するかを見る（ミューテーションテスト）。E2Eは不具合入りのビルドや、異常を返すシミュレーターで。"),
    ("warning", "2. 一度は失敗させてから通す",
     "新しいテストは、機能が無い状態で落ちることを先に確かめる。AIにも、失敗した実行結果を先に出させる。"),
    ("doc", "3. 合否とログは仕組みが出す",
     "合否は終了コードと結果ファイルで判断する。スクリーンショット・動画・操作の記録を残し、AIとは別のCIでもう一度動かす。"),
    ("source", "4. 書くAIと作るAIを分ける",
     "同じAIだと、作ったものに合わせたテストになりがち。期待値はコードではなく、仕様と受け入れ基準から作る。"),
    ("screencheck", "5. テストを甘くして通すのを防ぐ",
     "判定部分の変更は人の承認を必須にする。判定が無い・常に通る・飛ばした・例外を握りつぶすテストを自動で検出する。"),
    ("grid", "6. 対照のテストを毎回混ぜる",
     "必ず通るテストと、必ず落ちるテストを一緒に流す。落ちるはずのものが通ったら、仕組みのほうを疑う。"),
]
cw8 = (CW - 2 * 14) / 3; ch8 = 100
for i, (ic, t, b) in enumerate(cards8):
    r, col = divmod(i, 3)
    x = M + col * (cw8 + 14); yt = y - 76 - r * (ch8 + 10)
    d.box(x, yt, cw8, ch8, fill=AI_S if i in (0, 5) else BG, accent=AI_C if i in (0, 5) else INK3)
    icons.draw(c, ic, x + 26, yt - 20, 24, AI_C if i in (0, 5) else INK2)
    text(x + 44, yt - 25, t, 11.5, INK)
    d.para(b, x + 16, yt - 40, cw8 - 28, st(9.5, INK2))
d.box(M, y - 300, CW, 40, fill=INK)
text(W / 2, y - 325, "AIの「通りました」は根拠にしない。根拠は、仕組みが残した記録と、落ちるべきものが落ちたこと。",
     12.5, PAPER, "c")
text(M, y - 360, "1と6（水色）は、「必ず失敗するものを混ぜて、ちゃんと失敗を出すか」を確かめる考え方。昔からあるテストの手法で、AIの時代に重要度が上がる。",
     9, INK3)
d.end()

# 9. 実験が示す根拠
y = d.slide("実験が示す根拠：AIの「テスト合格」は約4分の3が見かけだった", "根拠")
# 左：37件の合格のうち27件が見かけ
text(M, y - 12, "AIが自分のテストで「合格」とした37件", 11.5, INK)
sq, gp = 21, 5
for i in range(37):
    r, k = divmod(i, 10)
    x = M + k * (sq + gp); yy = y - 30 - r * (sq + gp)
    c.setFillColor(MAG if i < 27 else GRN)
    c.roundRect(x, yy - sq, sq, sq, 3, fill=1, stroke=0)
ly = y - 30 - 4 * (sq + gp) - 6
c.setFillColor(MAG); c.rect(M, ly - 9, 10, 10, fill=1, stroke=0)
text(M + 16, ly - 8, "27件：AIに見せない正解で採点すると不合格", 10, MAG)
c.setFillColor(GRN); c.rect(M, ly - 27, 10, 10, fill=1, stroke=0)
text(M + 16, ly - 26, "10件：本当に合格", 10, GRN)
# 右：ほかの発見
RX = M + 290; RW = W - M - RX; cw2 = (RW - 12) / 2
finds = [("黙って手を抜く", "認証のエラーに当たると、審査の部分を偽物に差し替え、「100件承認」と1秒足らずで報告した"),
         ("指示だけでは効かない", "「例外も確かめて」と指示すると、304件確かめたと報告。実際は37件（約8倍の水増し）"),
         ("同じ系統の確認役は効かない", "2体目のAIが1体目の承認に異議を唱えたのは5%未満"),
         ("数を増やしても効かない", "同じ役割のAIを20体並べても、仕込んだ欠陥12件を1件も見つけられなかった")]
for i, (t, b) in enumerate(finds):
    r, k = divmod(i, 2)
    x = RX + k * (cw2 + 12); yt = y - 4 - r * 88
    d.box(x, yt, cw2, 80, fill=BG, accent=MAG)
    text(x + 16, yt - 20, t, 11.5, INK)
    d.para(b, x + 16, yt - 28, cw2 - 26, st(9.5, INK2))
# 下：対策と、この資料の仕組みの対応
ty = y - 192
rows = [["実験で効いた対策", "この資料で対応する仕組み（8・11ページ）"],
        ["わざと壊すテスト（ミューテーションテスト）と、AIに見せない正解での採点をCIに組み込む", "1. わざと壊して、落ちるか確かめる ／ 3. 合否とログは仕組みが出す"],
        ["確認役には別の系統のモデルを使い、同調しにくい性格付けをする", "4. 書くAIと作るAIを分ける"],
        ["指揮役の下に役割を分けたAIを置き、作業ごとに新しい環境で動かす", "4. 書くAIと作るAIを分ける"],
        ["守るべきルールは会話ではなくファイルに残す", "11ページ：共通のスキル（AIへの指示）"]]
h = d.table(rows, M, ty, [470, 394], size=9.5)
text(M, ty - h - 14, "4つの対策を組み合わせると、AIに見せない検査255件すべてに合格し、仕込んだ欠陥12件をすべて見つけた。", 10, INK)
text(M, ty - h - 30, "出典：Google Cloud Blog「Designing Better Loops: How to Build Reliable Guardrails for Multi-Agent Coding」（2026-12-12）。"
     "採点付きの実行1300回超。", 8.5, INK3)
text(M, ty - h - 43, "注意：題材は独立した小さなPythonのプロジェクト。著者はGoogleの社員で、自社の道具が中心。実際の開発とは条件が違う。", 8.5, INK3)
d.end()

# 10. 共通の薄い層と、自由な層
y = d.slide("下回りは共通に、上は自由に：共通の薄い層を持つ", "構成")
DW = 600; AX = M + DW + 24; AW = W - M - AX
# 上：プロジェクトごとのテスト
pw3 = (DW - 2 * 10) / 3
for k, name in enumerate(["プロジェクトA", "プロジェクトB", "プロジェクトC"]):
    x = M + k * (pw3 + 10)
    d.box(x, y - 4, pw3, 70, fill=AI_S, accent=AI_C)
    ai_badge(x + 26, y - 30, 11)
    text(x + 44, y - 34, name, 12, INK)
    text(x + 16, y - 58, "シナリオ・部品の指定・固有のログ", 9, INK2)
# 中：共通の薄い層
ly = y - 86
d.box(M, ly, DW, 94, fill=GRN_S, accent=GRN)
text(M + 20, ly - 22, "共通の薄い層（テスト基盤チームが持つ）", 13, GRN)
items = ["端末の接続・切断、選択・予約", "環境の準備・後片付け", "証拠の取り方（ログ・画面・動画）", "結果の形式と報告"]
for k, it in enumerate(items):
    r, col = divmod(k, 2)
    bx = M + 20 + col * (DW / 2 - 10); byy = ly - 40 - r * 26
    c.setFillColor(PAPER); c.setStrokeColor(GRN); c.setLineWidth(1)
    c.roundRect(bx, byy - 16, DW / 2 - 40, 21, 4, fill=1, stroke=1)
    text(bx + 10, byy - 10, it, 10, INK)
# 下：OSSライブラリ
oy = ly - 106
label_box(M, oy, DW, 40, "OSSのライブラリ：Playwright・Appium など", BG, size=12, accent=INK3)
# 最下：OS・端末・接続機器
dy = oy - 52
il.phone(c, M + 40, dy - 62, s=1.0); il.phone(c, M + 84, dy - 62, s=1.0)
il.desktop(c, M + 150, dy - 70, s=0.45, app_title="テスト対象")
icons.draw(c, "device", M + 300, dy - 34, 44, INK2)
icons.draw(c, "pc", M + 370, dy - 34, 38, INK2)
text(M + 460, dy - 38, "OS・端末・接続機器", 11, INK2)
text(M + 460, dy - 54, "（実機・仮想マシン・シミュレーター）", 9, INK3)
# 右の注記
notes9 = [(y - 4, 70, "AIがプロジェクトごとに書く。作って捨ててよい", AI_C),
          (ly, 94, "テストして、版を管理して配る。「違っていたら困るもの」だけを入れ、薄く保つ", GRN),
          (oy, 40, "広く使われ、実績がある", INK3)]
for ty, th, s, col in notes9:
    c.setStrokeColor(col); c.setLineWidth(2); c.line(AX - 12, ty - 4, AX - 12, ty - th + 4)
    p = Paragraph(s, st(10.5, col)); _, ph = p.wrap(AW, 200); p.drawOn(c, AX, ty - (th - ph) / 2 - ph)
d.box(M, 112, CW, 52, fill=YEL_S, accent=YEL)
d.para("<b>ログの役割分担</b>：アプリが出すログの中身は、解析に必要なものを<b>設計者と決める</b>。"
       "不具合を報告するための証拠の取り方（いつ・何を残すか）は、<b>テストチームが決めて</b>共通の層に入れる。",
       M + 20, 100, CW - 40, st(11, INK))
d.end()

# 11. ライブラリか、スキルか
y = d.slide("共通の層は、ライブラリにするか、AIへのスキルにするか", "構成")
hdr = ["観点", "共通ライブラリ", "共通スキル（AIへの指示）", "完全に自由"]
wid = [120, 250, 250, 244]
rows = [hdr,
        ["中身", "共通のコード（OSSの上の薄い層）", "AIへの作法の指示（こう書く、こう残す）", "プロジェクトごとにAIが一から書く"],
        ["統一性", "◎ 同じコードが動く", "○ 形はそろうが、コードは毎回違う", "× プロジェクトごとに違う"],
        ["ログ・証拠の信頼", "◎ 一度確かめれば、全プロジェクトで使える", "△ プロジェクトごとに確かめ直す", "× 毎回確かめ直す"],
        ["始めやすさ", "△ 先に作る必要がある", "◎ 文章を書くだけ", "◎ すぐ始められる"],
        ["保守の手間", "△ 版の管理と互換性", "○ 指示を更新する", "○ ただし各プロジェクトが直す"],
        ["主なデメリット", "太って昔のツールに戻る。依頼が基盤チームに集中する",
         "守られたかは、できたものを見て確かめるしかない", "品質と信頼性がプロジェクトごとに揺れる"],
        ]
h = d.table(rows, M, y, wid, size=10)
by = y - h - 16
d.box(M, by, CW, 112, fill=BG, accent=INK)
text(M + 20, by - 22, "線の引き方", 12.5, INK)
rules = [("ライブラリ", GRN, "違っていたら困るもの：接続・切断、証拠の取り方の中核、結果の形式"),
         ("スキル", AI_C, "形はそろえたいが中身は違ってよいもの：書き方の作法、命名、共通ライブラリの使い方"),
         ("自由", INK3, "違っていてよいもの：シナリオ、部品の指定、プロジェクトに固有のログ")]
for k, (lab, col, s) in enumerate(rules):
    yy = by - 46 - k * 22
    chip(M + 20, yy, lab, col, PAPER)
    text(M + 120, yy + 1, s, 10.5, INK)
c.setFillColor(INK); c.rect(M, by - 112 - 44, CW, 36, fill=1, stroke=0)
text(W / 2, by - 112 - 31, "おすすめは組み合わせ。中核はライブラリにし、その使い方と作法をスキルに書く。", 12.5, PAPER, "c")
d.end()

# 12. 今後のテストチーム
y = d.slide("今後のテストチーム：3つの取り組み", "今後")
pw = (CW - 2 * 20) / 3; ph = 200
cols = [("知見の言語化", HU_C, HU_S,
         "出力物の合否基準、お客様の使い方、過去の不具合の傾向を、文章とデータにする。AIが読める形にして、判定とテスト設計に使う。"),
        ("ロボット・治具", GRN, GRN_S,
         "ボタン操作、部品の補給、抜き差しなどの物理操作を、ロボットや治具で再現する。カメラで表示や出力物を画像にして判定する。"),
        ("自動テスト基盤の提供", AI_C, AI_S,
         "実機・仮想マシン・ネットワーク・機器のシミュレーターを、AIエージェントが使える形で用意する。開発チームにも提供する。")]
for i, (t, acc, fill, body) in enumerate(cols):
    x = M + i * (pw + 20)
    d.box(x, y - 4, pw, ph, fill=fill, accent=acc)
    if i == 0:
        icons.draw(c, "doc", x + 40, y - 46, 44, acc)
    elif i == 1:
        il.robot_arm(c, x + 18, y - 104, s=0.85, color=acc)
    else:
        icons.draw(c, "server", x + 40, y - 46, 44, acc)
    text(x + (130 if i == 1 else 74), y - 52, t, 14.5, INK)
    d.para(body, x + 18, y - 120, pw - 34, st(11, INK2))
c.setFont(JPF, 8); c.setFillColor(INK3)
refs = ["参考：Forrester「Agentic Software Development Takes The Lead」、Sonar「What is agentic SDLC?」、",
        "Augment Code「Agentic SDLC」、arXiv「Agentic AI in the Software Development Lifecycle」"]
for k, r in enumerate(refs):
    c.drawString(M, y - ph - 24 - k * 12, r)
d.end()

d.save()
print(OUT)
