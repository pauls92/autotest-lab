# autotest-lab

E2E自動テストの個人的な実験場。

- `macos/` — macOSのアクセシビリティAPI（AXUIElement）を Python（pyobjc）から使ったGUI自動操作の実験。画面の棚卸し（`ax_dump.py`）、操作（`ax_driver.py`）、画面遷移の探索（`ax_crawl.py`）、TextEditや市販のデスクトップアプリを題材にしたテスト
- `tools/` — reportlab で16:9のスライドPDFを描くための部品（`slidekit.py`）、アイコン（`icons.py`）、イラスト（`illustrations.py`）
- `notes/` — 一般論の壁打ちをまとめたスライド（`build.py` で PDF を作り直せる）。GUI自動操作の技術の比較（`gui_automation_landscape/`）、AIドリブンテストの適用範囲（`ai_driven_testing/`）、AI時代のテストチームの役割（`test_team_roles/`）、Agentic SDLC時代のテストチームの役割（`agentic_sdlc_test_roles/`）、AIテストの動向と他社事例・テスト専門会社のサービスの調査（`ai_testing_trends/`）、QAエンジニアとは（`qa_engineer/`）
