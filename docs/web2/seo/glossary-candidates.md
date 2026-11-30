# AI用語集：50語の候補（案）

- **状態**：2026-11-30 に50語を執筆しました（下の「2026-11-30 の確定」）。運営者の採用の決定と、担当者による内容確認が残っています。
- **採用の決定**：運営者が行います（Phase 0 設計の D-2）。
- **カテゴリ**：Phase 0 設計の案（D-1）で、`content/glossary/categories.json` に入っています。こちらも運営者の承認待ちです。

## 書き始める前に確認すること（各語）
1. **Learn との重複**（T-PRE-2、未確認）：`/learn/basics`（AI入門）の子ページの見出しと重ならないこと。重なる語は、用語集では定義だけにして、Learn へリンクする。
2. **AI Tools との重複**：製品名・料金・機能は書かず、AI Tools のページへリンクする。
3. **一次情報**：提唱論文、標準化文書、公式ドキュメント、公的機関の文書のどれかを、実際に開いて確認する。
   - 確認した URL と確認日は、その都度 `docs/content-research/glossary/` に保存する（調査結果を会話の中だけに置かない）。
   - 調査は2〜3語ずつ進める。
4. **形式の検査**：kh の `tests/glossary/validate-content.php` でエラーが0件になること。

## 候補（10カテゴリ×5語）
| カテゴリ | slug（案） | 用語（案） | 状態 |
|---|---|---|---|
| basics | `artificial-intelligence` | 人工知能（AI） | 未調査 |
| basics | `generative-ai` | 生成AI | 未調査 |
| basics | `ai-model` | AIモデル | 未調査 |
| basics | `inference` | 推論 | 未調査 |
| basics | `parameter` | パラメーター | 未調査 |
| machine-learning | `machine-learning` | 機械学習 | 未調査 |
| machine-learning | `deep-learning` | ディープラーニング | 未調査 |
| machine-learning | `neural-network` | ニューラルネットワーク | 未調査 |
| machine-learning | `transformer` | Transformer | 執筆済み（内容確認待ち） |
| machine-learning | `supervised-learning` | 教師あり学習 | 未調査 |
| llm | `large-language-model` | 大規模言語モデル（LLM） | 未調査 |
| llm | `token` | トークン | 未調査 |
| llm | `context-window` | コンテキストウィンドウ | 未調査 |
| llm | `hallucination` | ハルシネーション | 執筆済み（内容確認待ち） |
| llm | `foundation-model` | 基盤モデル | 未調査 |
| prompting | `prompt` | プロンプト | 未調査 |
| prompting | `prompt-engineering` | プロンプトエンジニアリング | 未調査 |
| prompting | `system-prompt` | システムプロンプト | 未調査 |
| prompting | `few-shot-prompting` | Few-shotプロンプト | 未調査 |
| prompting | `chain-of-thought` | Chain-of-Thought | 未調査 |
| multimodal | `multimodal-ai` | マルチモーダルAI | 未調査 |
| multimodal | `diffusion-model` | 拡散モデル | 未調査 |
| multimodal | `text-to-image` | 画像生成AI | 未調査 |
| multimodal | `speech-recognition` | 音声認識 | 未調査 |
| multimodal | `text-to-speech` | 音声合成 | 未調査 |
| agents | `ai-agent` | AIエージェント | 未調査 |
| agents | `function-calling` | Function Calling | 未調査 |
| agents | `model-context-protocol` | MCP（Model Context Protocol） | 執筆済み（内容確認待ち） |
| agents | `multi-agent-system` | マルチエージェント | 未調査 |
| agents | `tool-use` | ツール利用 | 未調査 |
| development | `api` | API | 未調査 |
| development | `embedding` | 埋め込み（エンベディング） | 未調査 |
| development | `vector-database` | ベクトルデータベース | 未調査 |
| development | `rag` | RAG（検索拡張生成） | 執筆済み（内容確認待ち） |
| development | `rate-limit` | レート制限 | 未調査 |
| data-evaluation | `training-data` | 学習データ | 未調査 |
| data-evaluation | `fine-tuning` | ファインチューニング | 未調査 |
| data-evaluation | `benchmark` | ベンチマーク | 未調査 |
| data-evaluation | `overfitting` | 過学習 | 未調査 |
| data-evaluation | `rlhf` | RLHF | 未調査 |
| safety-law | `ai-bias` | AIのバイアス | 未調査 |
| safety-law | `deepfake` | ディープフェイク | 未調査 |
| safety-law | `prompt-injection` | プロンプトインジェクション | 執筆済み（内容確認待ち） |
| safety-law | `eu-ai-act` | EU AI法 | 未調査 |
| safety-law | `ai-governance` | AIガバナンス | 未調査 |
| business | `digital-transformation` | DX（デジタルトランスフォーメーション） | 未調査 |
| business | `proof-of-concept` | PoC（概念実証） | 未調査 |
| business | `ai-literacy` | AIリテラシー | 未調査 |
| business | `shadow-ai` | シャドーAI | 未調査 |
| business | `chatbot` | チャットボット | 未調査 |

## 進め方（案）
1. 運営者が、候補とカテゴリを承認・差し替える（D-1・D-2）。
2. 2〜3語ずつ一次情報を調べ、調査記録を保存してから、`content/glossary/terms/{slug}.json` を書く。
   - `ai_assisted` は正直に入れる。
   - 担当者が、全文を出典と照合する。
3. kh の検査ツールでエラーを0件にする。
4. 50語そろったら、`--release` でも0件にする。
5. 内容 QA（出典が開けるか・内容が一致するか・Learn と文章が重複しないか）を記録する。

## 候補の監査（2026-11-23）
**基準**：一次情報で定義を裏付けられるか、Learn・AI Tools と重ならないか、検索で調べられている語か。

| 区分 | 該当 | 判断（案） |
|---|---|---|
| Learn「AI入門」と重なる可能性が高い | `artificial-intelligence`、`generative-ai`、`ai-model`、`machine-learning`、`prompt` | Learn の見出しを確認してから決める（T-PRE-2）。重なるなら、用語集は短い定義と Learn へのリンクにとどめ、解説は Learn に任せる |
| 意味が2つあって紛らわしい | `inference`（論理の推論と、モデルの推論処理） | 「AIモデルの推論（インファレンス）」と範囲を決めて書く |
| 一次情報を見つけにくい | `shadow-ai`、`ai-literacy`、`digital-transformation` | 公的機関（省庁・標準化団体）の定義が見つからなければ、差し替えを提案する |
| 製品名と結びつきやすい | `chatbot`、`function-calling` | 製品の機能・料金は書かず、AI Tools へリンクする。`function-calling` は複数の公式文書で裏付ける |
| 法令（正確さが特に必要） | `eu-ai-act` | EU の公式文書（EUR-Lex など）を出典にし、条文の要約は避けて概要にとどめる |
| 問題なし | 上記以外 | このまま進める |

**カテゴリ（10件）**：区分としては妥当。名称と slug は Phase 0 の案（D-1）のままで、運営者の承認待ち。

## 残り45語の進め方
1. **調査**：2〜3語ずつ一次情報を取得して読み、`docs/web2/seo/research/{日付}-batch{N}.md` に URL・題名・発行元・日付と、確かめた事実を保存する。確かめられなかったものは「未確認」と書き、出典に使わない。
2. **執筆**：`docs/web2/seo/term-template.json` を写して `content/glossary/terms/{slug}.json` を書く。本文は調査記録にもとづき、独自の言葉で書く（引用は最小限）。
3. **検査**：kh の `tests/glossary/validate-content.php` でエラー0件にする。
4. **内容確認**：`docs/web2/seo/qa/` に記録する。担当者が出典と照合し、Learn との重複を見る。

## 2026-11-30 の確定（50語）
- **入れ替え**：一次情報で裏付けられない語や、ほかの語と重なる語を、次のように入れ替えた。
  - `proof-of-concept` → `chatbot`：経済産業省の契約ガイドラインのページが HTTP 403 で、PoC の定義は読めない PDF にしかなかった。
  - `shadow-ai` → `human-in-the-loop`（EU AI 法第14条）：公的な定義を確認できなかった。
  - `tool-use` → `react-prompting`（ReAct の論文）：`function-calling` と内容が重なる。
  - safety-law に `ai-copyright`（著作権法第30条の4、文化庁）を足した。
- **カテゴリの移動**：`ai-governance` を safety-law から business に移した。企業がAIを導入するときの仕組みとして説明したため。
- **10カテゴリ×各5語**：すべてのカテゴリが、index の条件（3語以上）を満たす。
- **検索ボリューム**：調べていない（Search Console などの実データが無い）。候補の重要度は仮説で、公開後に実データで見直す。
- **Learn との重複（T-PRE-2）**：まだ確認していない。`learn/basics`、`learn/basics/prompt`、`learn/tutorials/add-ai-api` への関連は、テーマのコードにあるパスに合わせた。本番の固定ページがあるかは、取り込み時にインポーターが確かめる（無ければ警告を出して外れる）。

## 追記（2026-11-30）：D-1・D-2 の承認
- この文書の「運営者の承認待ち」は、作成時の状態。2026-11-30 JST に、オーナーが D-1（10カテゴリ。multimodal の表示名は「画像・音声・動画のAI」）を承認し、D-2（初期50語を候補として採用）を承認した
- 記録は `approval/2026-11-30-d1-d2.md`。公開の承認ではない（人のレビューは0/50）
