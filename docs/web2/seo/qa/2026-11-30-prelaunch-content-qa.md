# 公開前コンテンツ最終整理（SEO-2）：Learn との重複と関連リンク、2026-11-30

- 基準：integrate/web2 `26e46bd`。ブランチ `web2/seo/prelaunch-content-qa`（seo stream のみ）
- 本番は公開 GET のみ（2026-11-30）。Learn の目次と記事、計38ページを取得し、すべて HTTP 200 だった
  - canonical はすべて自分自身。robots は index。例外は `/learn/motion/compose/` の1件で、noindex, follow
  - 対象にした Learn の記事は、すべて WordPress の固定ページ（body の page-id で確認）で、`/learn/` の下にある。インポーターの learn_pages はこれを解決できる

## 方針
- 用語集：定義・意味・概要・短い具体例・注意点・関連用語。Learn：詳しい解説・手順・実践・応用
- 文字数を機械的に減らさない。検索意図と独自の価値が違えば、両方を残す
- Learn へのリンクは、そのページに専用の記事か、その語の H2・H3 の節がある場合だけにする。存在しないページや、目次ページへの関係の薄い誘導は置かない

## 重点3語の判断

### 人工知能（AI）（`artificial-intelligence`）

- Learn：`/learn/basics/what-is-ai/`「AIとは？生成AI・LLM・ChatGPTの違いを初心者向けにわかりやすく解説」 h1「AIとは？」、canonical 自分自身、robots `max-image-preview:large, max-snippet:-1, max-video-preview:-1`、本文 約2220字
  - H2：AI・生成AI・LLMは何が違う？／生成AIでは何ができる？／AIモデルとAIサービスは違う／まず知っておきたいAI／プロンプトとは？／AIを使うだけでなく、AIで作る／AIを使うときに注意すること／AI初心者はこの順番で学ぶ／AIは、知るだけでは変わらない。／関連記事
- 想定検索意図：「AIとは」「人工知能 意味」：AIの公式な定義を短く知りたい
- 重複度：中（同じ見出し語「AIとは」）
- 用語集に残す説明：OECD の公式な定義、定義の3つのポイント、身近な例、よくある誤解
- Learn へ送る説明：AI・生成AI・LLM の違いの全体像、生成AIでできること、AIモデルとサービスの違い、学ぶ順番
- 関連リンクの位置：関連の「Learnで学ぶ」に what-is-ai を置く（目次の /learn/basics/ から置き換え）
- 修正：related.learn_pages を learn/basics → learn/basics/what-is-ai。本文は変えない
- 判断の根拠：用語集は公的な定義（OECD）という独自の価値があり、Learn は入門の道案内で深さと目的が違う。定義の一文が重なるだけで、同じ説明の繰り返しではない

### プロンプト（`prompt`）

- Learn：`/learn/basics/prompt/`「プロンプトとは？ChatGPT・Claudeで使えるAIへの指示方法を初心者向けに解説」 h1「プロンプトとは？」、canonical 自分自身、robots `max-image-preview:large, max-snippet:-1, max-video-preview:-1`、本文 約12316字
  - H2：プロンプトとは？意味を具体例で理解する／なぜプロンプトでAIの回答が変わるのか／良いプロンプトは「目的・背景・条件・出力形式」で考える／プロンプトの作り方：初めてでも進められる5ステップ／AIへ伝わりやすくする7つのコツ／コピーして使えるプロンプト例文8選／回答がずれたときは？原因別の改善方法／プロンプトエンジニアリングとは？／ChatGPT・Claude・Geminiで書き方は変わる？／プロンプトを使うときの注意点／実践練習：曖昧な依頼を改善してみる／プロンプトについてよくある質問
- 想定検索意図：「プロンプトとは」「プロンプト 意味」：言葉の意味を短く知りたい（書き方を知りたい人は Learn）
- 重複度：中〜高（同じ見出し語「プロンプトとは」）
- 用語集に残す説明：Google の ML 用語集による定義、含める要素（4つ）、1つの例、よくある誤解
- Learn へ送る説明：作り方の手順、7つのコツ、例文8選、改善方法、モデルごとの違い、練習、FAQ
- 関連リンクの位置：既存の learn/basics/prompt を維持
- 修正：変更なし
- 判断の根拠：用語集は約450字の定義と誤解の訂正、Learn は約1.2万字の実践ガイド。Learn の「プロンプトとは？意味を具体例で理解する」節と定義が重なるが、用語集は出典つきの短い定義に限っており、手順や例文は持たない。両方の維持が妥当。検索結果での競合は公開後に Search Console で確認する

### AIエージェント（`ai-agent`）

- Learn：`/learn/basics/ai-agent/`「AIエージェントとは？生成AIとの違い・仕組み・活用例」 h1「AIエージェントとは？」、canonical 自分自身、robots `max-image-preview:large, max-snippet:-1, max-video-preview:-1`、本文 約5484字
  - H2：AIエージェントとは？簡単に解説／生成AI・ChatGPT・AIエージェントの違い／決まった自動化・RPAとは何が違う？／AIエージェントが動く仕組み／AIエージェントで何ができる？／2026年の具体例：MuseとGoogle CC／マルチエージェントとは？／AIエージェントのリスクと対策／AIエージェントを小さく導入する5ステップ／AIエージェントの料金は何で決まる？／仕事を任せるには、確認できる仕組みが必要／AIエージェントについてよくある質問
- 想定検索意図：「AIエージェントとは」：仕組みの定義と、ワークフローとの違いを知りたい（導入・活用は Learn）
- 重複度：中（同じ見出し語「AIエージェントとは」）
- 用語集に残す説明：Anthropic の「ワークフロー／エージェント」の区別、使いどころ、注意点（権限・承認・記録）
- Learn へ送る説明：生成AI・RPA との違いの詳細、仕組み、活用例、2026年の製品例、導入5ステップ、料金、FAQ
- 関連リンクの位置：関連の「Learnで学ぶ」に learn/basics/ai-agent を追加（これまで Learn のリンクなし）
- 修正：related.learn_pages に learn/basics/ai-agent を追加。本文は変えない
- 判断の根拠：用語集は一次情報（Anthropic）の区別を短く示す定義、Learn は導入・活用まで含む長い解説で、目的が違う。重なるのは「固定の流れとの違い」の観点だけで、出典と書き方が別

- 残るリスク：用語集の題名は「{用語}とは？意味をわかりやすく解説」で、テーマ（kh）が決めている。そのため、3語は Learn と同じ「〜とは」の検索語で並ぶ可能性がある。本文の役割は分けたので、公開後に Search Console で両方の表示回数・順位を見て判断する。題名の変更が必要なら、kh stream の別の PR で行う（今回は変更しない）

## 50語の Learn 重複スクリーニング

Learn 38ページの題名・h1・H2・本文と、各語の題名・英語名・別名を照合した。

| 用語 | 想定検索意図 | Learn の対応ページ | 重複度 | 修正 | 根拠 |
|---|---|---|---|---|---|
| AIモデル（`ai-model`） | 「AIモデルとは」「AIモデル 意味」：定義と概要を短く知りたい | /learn/basics/what-is-ai/ | 低〜中（Learn の H2「AIモデルとAIサービスは違う」） | learn/basics → learn/basics/what-is-ai | 観点が違う（定義と、サービスとの区別） |
| 人工知能（AI）（`artificial-intelligence`） | 「AIとは」「人工知能 意味」：AIの公式な定義を短く知りたい | /learn/basics/what-is-ai/ | 中（同じ見出し語「AIとは」） | related.learn_pages を learn/basics → learn/basics/what-is-ai。本文は変えない | 用語集は公的な定義（OECD）という独自の価値があり、Learn は入門の道案内で深さと目的が違う。定義の一文が重なるだけで、同じ説明の繰り返しではない |
| 生成AI（`generative-ai`） | 「生成AIとは」「生成AI 意味」：定義と概要を短く知りたい | /learn/basics/what-is-ai/ | 低〜中（Learn の H2「AI・生成AI・LLMは何が違う？」「生成AIでは何ができる？」） | learn/basics → learn/basics/what-is-ai | 節の一部が重なるが、Learn は全体像、用語集は定義 |
| 推論（インファレンス）（`inference`） | 「推論とは」「推論 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| パラメーター（`parameter`） | 「パラメーターとは」「パラメーター 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| ディープラーニング（深層学習）（`deep-learning`） | 「ディープラーニングとは」「ディープラーニング 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 機械学習（`machine-learning`） | 「機械学習とは」「機械学習 意味」：定義と概要を短く知りたい | —（Learn に機械学習の説明は無い） | なし | learn/basics → なし | 目次ページ（本文約250字）に機械学習の説明が無く、関係の薄い誘導になるため |
| ニューラルネットワーク（`neural-network`） | 「ニューラルネットワークとは」「ニューラルネットワーク 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 教師あり学習（`supervised-learning`） | 「教師あり学習とは」「教師あり学習 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| Transformer（`transformer`） | 「Transformerとは」「Transformer 意味」：定義と概要を短く知りたい | — | なし | learn/basics → なし | Learn に Transformer の説明が無い |
| コンテキストウィンドウ（`context-window`） | 「コンテキストウィンドウとは」「コンテキストウィンドウ 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 基盤モデル（`foundation-model`） | 「基盤モデルとは」「基盤モデル 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| ハルシネーション（`hallucination`） | 「ハルシネーションとは」「ハルシネーション 意味」：定義と概要を短く知りたい | /learn/basics/what-is-ai/ | 低（Learn の H2「AIを使うときに注意すること」） | learn/basics → なし | Learn の H2「AIを使うときに注意すること」は約3文で、ハルシネーションの語も無い。方針（専用の記事か、その語の節）を満たさないので外した。what-is-ai はオーナーの判断で追加してよい候補 |
| 大規模言語モデル（LLM）（`large-language-model`） | 「大規模言語モデルとは」「大規模言語モデル 意味」：定義と概要を短く知りたい | /learn/basics/what-is-ai/ | 低〜中（Learn の H2「AI・生成AI・LLMは何が違う？」） | learn/basics/what-is-ai を追加 | Learn は LLM を1行で位置づけるだけで、定義の説明は用語集にしかない |
| トークン（`token`） | 「トークンとは」「トークン 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| Chain-of-Thought（思考の連鎖）（`chain-of-thought`） | 「Chain-of-Thoughtとは」「Chain-of-Thought 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| Few-shotプロンプト（`few-shot-prompting`） | 「Few-shotプロンプトとは」「Few-shotプロンプト 意味」：定義と概要を短く知りたい | /learn/basics/prompt/ | 低（Learn の H3「3．回答例を一つ見せる」） | learn/basics/prompt を追加 | Learn はコツの1つとして扱うだけ |
| プロンプト（`prompt`） | 「プロンプトとは」「プロンプト 意味」：言葉の意味を短く知りたい（書き方を知りたい人は Learn） | /learn/basics/prompt/ | 中〜高（同じ見出し語「プロンプトとは」） | 変更なし | 用語集は約450字の定義と誤解の訂正、Learn は約1.2万字の実践ガイド。Learn の「プロンプトとは？意味を具体例で理解する」節と定義が重なるが、用語集は出典つきの短い定義に限っており、手順や例文は持たない。両方の維持が妥当。検索結果での競合は公開後に Search Console で確認する |
| プロンプトエンジニアリング（`prompt-engineering`） | 「プロンプトエンジニアリングとは」「プロンプトエンジニアリング 意味」：定義と概要を短く知りたい | /learn/basics/prompt/ | 低〜中（Learn の H2「プロンプトエンジニアリングとは？」） | 変更なし | Learn は実践の節。用語集は定義 |
| システムプロンプト（`system-prompt`） | 「システムプロンプトとは」「システムプロンプト 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 拡散モデル（`diffusion-model`） | 「拡散モデルとは」「拡散モデル 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| マルチモーダルAI（`multimodal-ai`） | 「マルチモーダルAIとは」「マルチモーダルAI 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 音声認識（`speech-recognition`） | 「音声認識とは」「音声認識 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 画像生成AI（`text-to-image`） | 「画像生成AIとは」「画像生成AI 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 音声合成（`text-to-speech`） | 「音声合成とは」「音声合成 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| AIエージェント（`ai-agent`） | 「AIエージェントとは」：仕組みの定義と、ワークフローとの違いを知りたい（導入・活用は Learn） | /learn/basics/ai-agent/ | 中（同じ見出し語「AIエージェントとは」） | related.learn_pages に learn/basics/ai-agent を追加。本文は変えない | 用語集は一次情報（Anthropic）の区別を短く示す定義、Learn は導入・活用まで含む長い解説で、目的が違う。重なるのは「固定の流れとの違い」の観点だけで、出典と書き方が別 |
| Function Calling（関数呼び出し）（`function-calling`） | 「Function Callingとは」「Function Calling 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| MCP（Model Context Protocol）（`model-context-protocol`） | 「MCPとは」「MCP 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| マルチエージェント（`multi-agent-system`） | 「マルチエージェントとは」「マルチエージェント 意味」：定義と概要を短く知りたい | /learn/basics/ai-agent/ | 低〜中（Learn の H2「マルチエージェントとは？」） | learn/basics/ai-agent を追加 | Learn は短い節、用語集は定義 |
| ReAct（推論と行動）（`react-prompting`） | 「ReActとは」「ReAct 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| API（`api`） | 「APIとは」「API 意味」：定義と概要を短く知りたい | /learn/tutorials/add-ai-api/, /learn/development/web-basics/ | 低（Learn の H2「AI APIとは？」「APIとは？」） | learn/development/web-basics を追加 | 用語集は定義。Learn は手順と仕組み |
| 埋め込み（エンベディング）（`embedding`） | 「埋め込みとは」「埋め込み 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| RAG（検索拡張生成）（`rag`） | 「RAGとは」「RAG 意味」：定義と概要を短く知りたい | — | なし（Learn の prompt の囲みの小見出し「RAGやファインチューニングとの違い」で1段落だけ触れる） | learn/basics → なし | 目次に RAG の説明が無い。prompt の1段落はプロンプトとの違いの説明で、RAG の学習先としては薄い（オーナーの判断で追加してもよい候補） |
| レート制限（`rate-limit`） | 「レート制限とは」「レート制限 意味」：定義と概要を短く知りたい | /learn/tutorials/add-ai-api/ | 低（Learn の H2「STEP 20：無制限にAPIを呼ばせない」） | learn/tutorials/add-ai-api を追加 | 用語集は受け手側の定義、Learn は提供側の実装 |
| ベクトルデータベース（`vector-database`） | 「ベクトルデータベースとは」「ベクトルデータベース 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| ベンチマーク（`benchmark`） | 「ベンチマークとは」「ベンチマーク 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| ファインチューニング（`fine-tuning`） | 「ファインチューニングとは」「ファインチューニング 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 過学習（`overfitting`） | 「過学習とは」「過学習 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| RLHF（人間のフィードバックによる強化学習）（`rlhf`） | 「RLHFとは」「RLHF 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| 学習データ（`training-data`） | 「学習データとは」「学習データ 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| AIのバイアス（`ai-bias`） | 「AIのバイアスとは」「AIのバイアス 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| AIと著作権（`ai-copyright`） | 「AIと著作権とは」「AIと著作権 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| ディープフェイク（`deepfake`） | 「ディープフェイクとは」「ディープフェイク 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| EU AI法（AI Act）（`eu-ai-act`） | 「EU AI法とは」「EU AI法 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| プロンプトインジェクション（`prompt-injection`） | 「プロンプトインジェクションとは」「プロンプトインジェクション 意味」：定義と概要を短く知りたい | — | 低（Learn の ai-agent の「外部情報による誘導」の1項目） | 変更なし | PRE-1 では /learn/development/safe-ai-development/ を候補にしたが、本文にプロンプトインジェクションの説明は無かった（Git・Preview・本番環境の基本）。ai-agent の1項目も短く、リンクは追加しない |
| AIガバナンス（`ai-governance`） | 「AIガバナンスとは」「AIガバナンス 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| AIリテラシー（`ai-literacy`） | 「AIリテラシーとは」「AIリテラシー 意味」：定義と概要を短く知りたい | /learn/basics/what-is-ai/ | 低（Learn の H2「AIを使うときに注意すること」「AI初心者はこの順番で学ぶ」） | learn/basics → なし | what-is-ai に「リテラシー」の語・節は無く、方針を満たさないので外した。初めて学ぶ人への導線として、オーナーの判断で追加してよい候補 |
| チャットボット（`chatbot`） | 「チャットボットとは」「チャットボット 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| DX（デジタルトランスフォーメーション）（`digital-transformation`） | 「DXとは」「DX 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |
| ヒューマン・イン・ザ・ループ（`human-in-the-loop`） | 「ヒューマン・イン・ザ・ループとは」「ヒューマン・イン・ザ・ループ 意味」：定義と概要を短く知りたい | — | なし | 変更なし | Learn の記事に、この語を扱う記事・見出しは無い。用語集だけで説明する |

## 関連リンク（related.learn_pages）の変更：14語（独立レビューの指摘で、hallucination・ai-literacy はリンクなしに変更）

| 用語 | 変更前 | 変更後 |
|---|---|---|
| `ai-agent` | なし | learn/basics/ai-agent |
| `multi-agent-system` | なし | learn/basics/ai-agent |
| `artificial-intelligence` | learn/basics | learn/basics/what-is-ai |
| `generative-ai` | learn/basics | learn/basics/what-is-ai |
| `ai-model` | learn/basics | learn/basics/what-is-ai |
| `large-language-model` | なし | learn/basics/what-is-ai |
| `hallucination` | learn/basics | なし |
| `ai-literacy` | learn/basics | なし |
| `api` | learn/tutorials/add-ai-api | learn/tutorials/add-ai-api, learn/development/web-basics |
| `rate-limit` | なし | learn/tutorials/add-ai-api |
| `few-shot-prompting` | なし | learn/basics/prompt |
| `machine-learning` | learn/basics | なし |
| `rag` | learn/basics | なし |
| `transformer` | learn/basics | なし |

- PRE-1 で「補足リンクを推奨」とした7語の結果
  - generative-ai・ai-model：what-is-ai に置き換え
  - large-language-model・multi-agent-system：追加
  - prompt-engineering・api：既存を維持（api には web-basics を追加）
  - prompt-injection：追加しない（理由は上の表）
- 主張・出典・検索意図は変えていない（リンクの変更だけ）。learn_pages のパスは、取り込み時にインポーターが固定ページとして解決する。見つからないパスは結ばずに警告を出す

## 本文の変更：1語

- `chatbot`（ルール型の説明の1文）
  - 変更前：「決まった質問には確実に答えられますが、想定外の質問には弱い傾向があります。」
  - 変更後：「想定した質問には、用意した回答を返せますが、想定外の質問には弱い傾向があります。」
  - 理由：「確実に答えられる」は出典（欧州委員会・AI法第50条）に無い言い過ぎ。主張の範囲を狭めただけで、出典・検索意図・verified_on は変えていない
  - 残る点：ルール型／AI型の分類と、日本での表示についての一文は、出典の範囲外の一般的な説明。人のレビューで残すか判断する（チェックシートで UNVERIFIED）

## 追記（2026-11-30）：SEO-3 での更新
- 上の「本文の変更：1語」で UNVERIFIED としていた chatbot は、SEO-3 で一次情報（IBM・AWS・欧州委員会）を照合して本文を直し、READY_FOR_HUMAN_REVIEW にした（`research/2026-11-30-chatbot-sources.md`）。別名「会話AI」は外した
- D-1・D-2 はオーナーが承認した（`approval/2026-11-30-d1-d2.md`）。Learn と重なる3語は、この文書の判断どおり両方を残す
