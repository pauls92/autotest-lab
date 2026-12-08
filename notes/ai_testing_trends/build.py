"""AIテストの動向と他社事例（公開情報の調査まとめ、スライドPDF）。

実行: python build.py  → 同じフォルダに ai_testing_trends.pdf を出力
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from slidekit import (Deck, st, W, H, M, INK, INK2, INK3, CYAN, CYAN_S, MAG, MAG_S,  # noqa: E402
                      GRN, GRN_S, YEL, YEL_S, BG, PAPER)
import icons  # noqa: E402

OUT = os.path.join(HERE, "ai_testing_trends.pdf")
FOOT = "autotest-lab ・ AIテストの動向と他社事例 公開情報の調査まとめ（2026-12）"
TOTAL = 12
CW = W - 2 * M
JPF = "HeiseiKakuGo-W5"

d = Deck(OUT, "AIテストの動向と他社事例", FOOT, TOTAL)
c = d.c


def text(x, y, s, size=10, color=INK, align="l"):
    c.setFont(JPF, size); c.setFillColor(color)
    {"l": c.drawString, "c": c.drawCentredString, "r": c.drawRightString}[align](x, y, s)


def note(y, s):
    d.para(s, M, y, CW, st(9, INK3))


# 1. 表紙
d.cover("autotest-lab ・ 調査まとめ",
        "AIテストの動向と",
        "他社事例・テスト専門会社のサービス",
        "AIによるテスト設計・生成・修復・失敗の切り分けの動向と、"
        "Web以外（モバイル・組み込み・機器制御）でAIテストがどこまで来ているかを整理する。",
        ["公開情報（企業ブログ・プレスリリース・論文）にもとづく。数値の多くは各社の自己申告。",
         "参考文献は最後のページ。"])

# 2. 要点
y = d.slide("要点：3つ", "サマリー")
pts = [
    ("AIテストは「1件ずつ作る」から「つなげて任せる」へ", CYAN, CYAN_S,
     "設計 → 生成 → 修復 → 失敗の切り分けを、役割を分けたAIエージェントに任せる形が広がっている。"
     "成果が出やすいのは、ログを読む<b>失敗の切り分け</b>と、社内情報を使った<b>テスト設計・生成</b>。"),
    ("事例はWebに偏る。モバイルは追いかけ中、組み込みは研究とパイロットの段階", YEL, YEL_S,
     "Webは画面の構造をテキストで読めて、環境も安く並列にできる。モバイルは2025〜26年に道具がそろい始めた。"
     "機器メーカーは社内の取り組みをほとんど公開しないので、<b>見えないこと＝挑戦していないこと</b>ではない。"),
    ("テスト専門会社はAIを前提にしたサービスへ移っている", MAG, MAG_S,
     "仕様書を起点に設計から実行まで自動で回すサービスや、テスト設計を支援するツールが出てきた。"
     "自社でやる部分と外部に任せる部分の線引きを見直す時期。"),
]
for i, (t, acc, fill, body) in enumerate(pts):
    yt = y - 4 - i * 128
    d.box(M, yt, CW, 116, fill=fill, accent=acc)
    text(M + 22, yt - 30, "%d. %s" % (i + 1, t), 15, INK)
    d.para(body, M + 22, yt - 44, CW - 44, st(11.5, INK2))
d.end()

# 3. AIテストの4つの領域
y = d.slide("AIテストの4つの領域と、いまの状況", "1. AIを使ったテスト")
areas = [
    ("doc", "テスト設計の支援", CYAN,
     "仕様書・設計書と観点カタログから、テスト観点や仕様書を作る。",
     "社内情報を検索して渡す（RAG）ほど精度が上がる。人のレビューは前提"),
    ("code", "テストの生成", CYAN,
     "テスト計画からテストコードを作る。Playwrightは計画・生成・修復の3つのエージェントを標準で持つ。",
     "AIが作ったテストは「通るのにバグを見逃す」ことがある"),
    ("wrench", "スクリプトの自動修復", YEL,
     "画面の変更で壊れた要素の指定（ロケータ）を直す。",
     "効果は画面と変更の内容しだい。期待値は書き換えさせない運用が推奨される"),
    ("magnify", "失敗原因の切り分け", GRN,
     "失敗ログをまとめ、不安定なテスト・環境・製品の不具合のどれが原因かを推定する。",
     "大規模な事例が多く、成果が出やすい。まず機械的にまとめてからAIに渡す"),
]
aw = (CW - 3 * 14) / 4
for i, (ic, t, acc, what, state) in enumerate(areas):
    x = M + i * (aw + 14)
    d.box(x, y - 4, aw, 250, fill=BG, accent=acc)
    icons.draw(c, ic, x + aw / 2, y - 44, 40, acc)
    text(x + aw / 2, y - 92, t, 13.5, INK, "c")
    h1 = d.para(what, x + 16, y - 108, aw - 28, st(10.5, INK2))
    text(x + 16, y - 124 - h1, "いまの状況", 10, acc)
    d.para(state, x + 16, y - 132 - h1, aw - 28, st(10.5, INK))
note(y - 268, "出典：Playwright公式ドキュメント（Test Agents）、一創・A-X・SmartBearの解説記事")
d.end()

# 4. 事例：失敗の切り分け
y = d.slide("事例：失敗原因の切り分け（トリアージ）", "1. AIを使ったテスト")
rows = [["会社・出典", "やっていること", "工夫・ポイント"],
        ["Salesforce", "1日600万件のテストから出る月15万件超の失敗を、AIエージェントで分類・振り分け",
         "社内ツールを約6週間で構築。導入前後の失敗パターンで効果を確かめた"],
        ["trivago", "CIの最後のジョブでLLMが失敗を分析",
         "疑う順番を「不安定テストの履歴 → インフラ → 変更による不具合」に固定。1つの環境で10件を超えて失敗したら、インフラ障害とみなしてAI分析を省略"],
        ["Cypress", "不安定テストを診断し、修正案を出すエージェント",
         "修正で本当に安定する場合だけ修正案を出し、それ以外はチケットを起票。確定した根本原因のパターンをファイルに貯める"],
        ["実務者の記事（DZone）", "AIの前に、失敗を機械的にクラスタリング",
         "60件の失敗が6グループにまとまった。この段階だけでも効果の大半が出る"],
        ["Uber（FlakyGuard、論文）", "不安定テストの自動修正",
         "LLMに渡す情報が足りないと根本原因を外す。渡す情報の選び方が重要"]]
d.table(rows, M, y - 4, [170, 300, 394], size=10.5)
note(y - 270, "共通する設計：①AIの前に機械的にまとめる ②渡す情報を絞る ③疑う順番を決めておく ④確定した原因を貯めて次に使う")
d.end()

# 5. 事例：テスト設計・生成
y = d.slide("事例：テスト設計・生成（業務システムと組み込み）", "1. AIを使ったテスト")
rows = [["会社・出典", "やっていること", "結果・ポイント"],
        ["TISインテック", "設計書とテスト観点カタログを入力に、生成AIでテスト仕様書を作る",
         "作成工数を約4割削減。出力は毎回変わるので、開発者のレビューを前提にしている"],
        ["日立・Astemo（車載）", "LLMとRAGに、実機コントローラ固有のAPI情報と現場のノウハウを組み込む。自然言語のテスト仕様から実機向けの統合テストスクリプトを生成",
         "マルチコアECUの統合テストのパイロットで工数43%削減。AIに実機を触らせず、スクリプト生成に使っている"],
        ["早稲田大学（研究）", "コンテキスト設計とRAGを組み合わせた試験設計",
         "実際の試験仕様書との一致率は全体で94%。入力情報が足りない部分は0%だったが、関連情報を足して改善"],
        ["Fraunhofer IESE（研究）", "車載の安全要件（ISO 26262）からLLMでテストケースを導出",
         "規格が求める属性を満たしているかで、生成結果を自動評価する仕組みも検討"]]
d.table(rows, M, y - 4, [170, 380, 314], size=10.5)
note(y - 280, "共通する点：社内の情報（API・観点・過去の知見）をどれだけAIに渡せるかで結果が決まる。人のレビューは外さない")
d.end()

# 6. 組み込み・機器分野の動向
y = d.slide("組み込み・機器制御の分野の動向", "2. 機器メーカーの取り組み")
d.para("機器メーカーは社内のテスト基盤をほとんど公開しない。公開されているのは、車載・通信機器の事例と研究が中心。",
       M, y - 4, CW, st(12, INK))
rows = [["分類", "事例・出典", "内容"],
        ["実機のスクリプト生成", "日立・Astemo", "社内API情報をRAGで渡し、実機向けのテストスクリプトを生成（前ページ）"],
        ["HILテストの支援", "Volvo・チューリッヒ大学（HIL-GPT）", "実機を組み込んだテスト環境（HIL）の業務を支援するアシスタント。現場のエンジニアが評価"],
        ["ファームウェアの切り分け", "Softtek（ネットワーク機器メーカー向け）", "テスト失敗の切り分け・診断・再構築をAIエージェントで行うパイロット"],
        ["カメラによる実機検証", "Intellias（車載）", "カメラの映像から、ソフトのバグや応答の遅れを見つける検証の仕組み"],
        ["実機をAIにつなぐ研究", "HIL arena ほか（arXiv）", "LLMエージェントが実機に書き込み・計測できると、難しいタスクの成功率が0%から80%に上がった"]]
d.table(rows, M, y - 36, [170, 260, 434], size=10.5)
note(y - 300, "傾向：AIに実機を自由に触らせるのではなく、①スクリプト生成 ②ログの切り分け ③人の支援、に使う事例が多い")
d.end()

# 7. テスト専門会社
y = d.slide("テスト専門会社の事例・サービス", "3. テスト専門会社")
rows = [["会社", "サービス・取り組み", "ポイント"],
        ["SHIFT", "「AIテストエージェント」（2026年2月）。AIテストセンター「ネムラナイ」も開設",
         "仕様書を起点に設計から実行まで自動化し、24時間365日稼働。テストケース1,000件の試算で、実行期間を最大80%短縮"],
        ["バルテス", "AIを使ったテスト支援ツール「TestScape」（2026年3月に正式運用）",
         "説明できるテスト設計を打ち出す。テストデータの準備、結果の分析、観点の抜け漏れチェックにもAIを使う"],
        ["AGEST", "組み込み向け自動テストの設計プロセス（JaSST'24で発表）",
         "実機の代わりにシミュレータを使う進め方など"],
        ["Softtek（海外）", "ファームウェアテストの失敗の切り分けをAIエージェントで",
         "ネットワーク機器メーカー向けのパイロット"],
        ["Intellias（海外）", "AIを使った検証プラットフォーム",
         "カメラ映像を使った実機検証"]]
d.table(rows, M, y - 4, [130, 330, 404], size=10.5)
note(y - 260, "日経xTECHは、テストに特化したAIモデルが出てきたことで、テスト専門会社の存在意義が問い直されていると報じている")
d.end()

# 8. なぜWebに偏るのか
y = d.slide("なぜAIテストの事例はWebに偏るのか", "考察")
reasons = [
    ("画面の状態が文字で読める", "DOM（ページの構造）をテキストで丸ごと取れる。LLMは文字が得意なので、操作対象の特定や自己修復がしやすい"),
    ("学習データが多い", "SeleniumやPlaywrightのコードがネット上に大量にあり、AIが最初から上手に書ける"),
    ("環境が安く用意できる", "ブラウザはクラウドでいくらでも並列に立ち上げられ、失敗しても何度でもやり直せる"),
    ("公開する文化がある", "Web企業は技術ブログで事例を出す。機器メーカーは社内のテスト基盤を競争力・機密として扱い、ほとんど公開しない"),
]
bw2 = (CW - 20) / 2
for i, (t, b) in enumerate(reasons):
    r, col = divmod(i, 2)
    x = M + col * (bw2 + 20); yt = y - 4 - r * 128
    d.card(x, yt, bw2, 114, "%d. %s" % (i + 1, t), b, accent=CYAN if i < 3 else MAG)
d.box(M, y - 274, CW, 56, fill=INK)
text(W / 2, y - 306, "事例が見えないこと ≠ 誰も挑戦していないこと", 16, PAPER, "c")
d.end()

# 9. 分野ごとの成熟度
y = d.slide("分野ごとの成熟度：Web・モバイル・組み込み", "考察")
cols = [
    ("Web", GRN, GRN_S, "実用段階",
     ["設計・生成・修復のエージェントが標準機能に（Playwright）",
      "失敗の切り分けの大規模な事例がある"]),
    ("モバイル（ネイティブ）", YEL, YEL_S, "道具がそろい始めた",
     ["Google「Journeys for Android Studio」：自然言語の手順をGeminiが画面を見て実行",
      "Maestro・AppiumがMCPサーバーを提供。エージェントが実機・エミュレータを操作し、手順をテストとして保存",
      "使い分け：AIで探索・作成、回帰は通常のスクリプトで"]),
    ("組み込み・機器制御", MAG, MAG_S, "研究・パイロット",
     ["実機をつなぐ研究とパイロットが中心",
      "うまくいっている例は、AIに実機を直接触らせず、スクリプト生成やログの切り分けに使う"]),
]
cw3 = (CW - 2 * 16) / 3
for i, (t, acc, fill, stage, items) in enumerate(cols):
    x = M + i * (cw3 + 16)
    d.box(x, y - 4, cw3, 250, fill=fill, accent=acc)
    text(x + 20, y - 34, t, 15, INK)
    text(x + 20, y - 56, stage, 11, acc)
    yy = y - 74
    for it in items:
        hh = d.para("・" + it, x + 20, yy, cw3 - 36, st(10.5, INK2))
        yy -= hh + 8
note(y - 268, "出典：Android Developers（Journeys）、Maestro blog、Appium MCP（GitHub）、QA.tech")
d.end()

# 10. 組み込みの壁と、うまくいっている共通点
y = d.slide("組み込み・機器制御の5つの壁と、うまくいっている共通点", "考察")
walls = [("状態が見えにくい", "DOMにあたるものがない。表示・機構・センサーの状態は、カメラ・ログ・計測器を通して見るしかない"),
         ("実機は高くて遅い", "台数が限られ、並列にできない。物理的な動作に時間がかかり、AIの試行錯誤と相性が悪い"),
         ("結果が毎回同じにならない", "物理条件・環境・ネットワークの影響で、AIが原因を取り違えやすい"),
         ("AIが社内APIを知らない", "機種固有のコマンドやAPIは学習データにない。何もしないと的外れなコードを書く"),
         ("安全面", "AIに実機を自由に操作させるリスク")]
lw = 470
yy = y - 4
for i, (t, b) in enumerate(walls):
    d.box(M, yy, lw, 60, fill=BG, accent=MAG)
    text(M + 18, yy - 22, "%d. %s" % (i + 1, t), 12.5, INK)
    d.para(b, M + 18, yy - 28, lw - 30, st(9.5, INK2))
    yy -= 66
rx = M + lw + 20; rw = CW - lw - 20
d.box(rx, y - 4, rw, 324, fill=GRN_S, accent=GRN)
text(rx + 20, y - 32, "うまくいっている例の共通点", 13.5, INK)
d.para("AIに<b>実機を直接触らせていない</b>。", rx + 20, y - 46, rw - 36, st(11.5, INK))
yy = y - 78
for s in ["社内のAPI・ノウハウをRAGで渡し、<b>スクリプトを生成</b>させる。実行は従来の仕組み",
          "ログは文字なので、<b>失敗の切り分け</b>はWebとほぼ同じように使える",
          "実機は、AIから<b>見える・触れる</b>形（API・CLI・MCP）にしてからつなぐ"]:
    hh = d.para("・" + s, rx + 20, yy, rw - 36, st(11, INK2))
    yy -= hh + 10
d.box(rx + 14, y - 250, rw - 28, 62, fill=PAPER)
d.para("AIが苦手なのは「実機のある世界」ではなく、<b>「AIから見えない・触れない状態」</b>",
       rx + 26, y - 262, rw - 52, st(11.5, GRN))
d.end()

# 11. 取り入れられそうなこと
y = d.slide("ハードウェア制御系のテストチームが取り入れられそうなこと", "まとめ")
tk = [
    ("magnify", "① 失敗の切り分けを自動化する", GRN, GRN_S, "効果が出やすく、リスクが低い",
     "夜間テストの失敗ログを機械的にまとめ、LLMに「不安定テストの履歴 → 実機・環境 → 今回の変更」の順で原因の候補を挙げさせる。"
     "確定した原因のパターンを貯めて、次の診断に使う。"),
    ("doc", "② 社内の情報をRAGで渡して、設計・生成する", CYAN, CYAN_S, "総工数で効果を測る",
     "機種固有のAPI・コマンド、過去のテスト観点、不具合の事例を検索できるようにし、テスト仕様書と実機向けスクリプトを生成する。"
     "人のレビューは前提にする。"),
    ("wrench", "③ 自己修復は範囲を絞って試す", YEL, YEL_S, "外部サービスとも比べる",
     "Web UIやモバイルアプリの部分で、Playwright・Maestro・Appiumのエージェント機能を小さく試す。"
     "「修復はロケータだけ、期待値は変えない」を先に決める。テスト専門会社のAIサービスとも費用対効果を比べる。"),
]
pw = (CW - 2 * 16) / 3
for i, (ic, t, acc, fill, tag, body) in enumerate(tk):
    x = M + i * (pw + 16)
    d.box(x, y - 4, pw, 250, fill=fill, accent=acc)
    icons.draw(c, ic, x + 36, y - 38, 34, acc)
    d.para(t, x + 62, y - 22, pw - 76, st(12.5, INK))
    text(x + 20, y - 78, tag, 10, acc)
    d.para(body, x + 20, y - 88, pw - 36, st(10.5, INK2))
d.box(M, y - 270, CW, 62, fill=INK)
d.para("土台：機器の操作（ジョブの投入・パネル操作・状態とログの取得・出力結果の画像取得）を、"
       "API・CLI（できればMCPサーバー）として整え、AIから見える・触れる形にする",
       M + 24, y - 284, CW - 48, st(12.5, PAPER))
d.end()

# 12. 参考文献
y = d.slide("参考文献", "出典")
refs = [
    "【AIテスト全般】",
    "Playwright Test Agents https://playwright.dev/docs/test-agents",
    "一創 AIテスト自動化 https://www.issoh.co.jp/md/tech/8442 ／ A-X https://a-x.inc/blog/ai-test-automation/",
    "SmartBear https://smartbear.com/blog/artificial-intelligence-in-test-automation/",
    "【失敗の切り分け】",
    "Salesforce https://engineering.salesforce.com/how-ai-test-automation-cut-developer-productivity-bottlenecks-by-30-at-scale/",
    "trivago https://tech.trivago.com/post/2026-04-15-my-2-cents-ill-gladly-spend-them-to-stop-staring-at-test-logs",
    "Cypress https://dev.to/cypress/teaching-an-agent-to-triage-flaky-tests-and-to-know-when-not-to-jnh",
    "DZone https://dzone.com/articles/ai-ci-test-failure-triage ／ FlakyGuard https://arxiv.org/html/2511.14002v1",
    "【テスト設計・生成】",
    "TISインテック（@IT） https://atmarkit.itmedia.co.jp/ait/articles/2605/28/news007.html",
    "日立・Astemo（IT Leaders） https://it.impress.co.jp/articles/-/28796",
    "早稲田大学 https://www.waseda.jp/inst/smartse/assets/uploads/2026/09/01a35957192caa66c6c04405070a6b89.pdf",
    "Fraunhofer IESE https://www.iese.fraunhofer.de/blog/software-testing-test-case-generation-using-ai-llm/",
    "【組み込み・機器】",
    "HIL-GPT https://arxiv.org/html/2511.22584v1 ／ HIL arena https://arxiv.org/html/2606.16190",
    "LoopHIL https://arxiv.org/pdf/2610.24231 ／ EmbedGym https://arxiv.org/pdf/2611.21845",
    "Softtek https://www.softtek.com/ai-driven-firmware-testing",
    "Intellias https://intellias.com/ja/ai-in-engineering-garage-bridge-gap-in-vehicle-validation/",
    "【モバイル】",
    "Journeys for Android Studio https://developer.android.com/studio/gemini/journeys?hl=ja",
    "Maestro https://maestro.dev/blog/mobile-ui-testing-with-coding-agents ／ Appium MCP https://github.com/appium/mcp-appium",
    "QA.tech https://qa.tech/blog/mobile-test-automation-with-ai-agents",
    "【テスト専門会社】",
    "SHIFT https://www.shiftinc.jp/news/20260205_ai_testing_agent/",
    "日経xTECH（バルテス・SHIFT） https://xtech.nikkei.com/atcl/nxt/column/18/02890/071200003/",
    "AGEST（JaSST'24） https://www.jasst.jp/symposium/jasst24tokyo/document/C3-2.pdf",
]
yy = y + 2
for r in refs:
    head = r.startswith("【")
    c.setFont(JPF, 9.5 if head else 8.5); c.setFillColor(CYAN if head else INK2)
    c.drawString(M, yy, r)
    yy -= 13.2
d.end()

d.save()
print(OUT)
