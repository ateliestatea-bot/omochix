# PR #110：人間レビュー引継ぎシート（2026-12-03 作成／2026-12-05 日本語化）

> **未承認資料**：人間レビュー 0/50、法務レビュー PENDING、公開判定 NO-GO。この文書は担当者の確認作業を支援するものであり、レビュー済み・承認済みを示すものではありません。

## 0. 確認の順序（共通手順）
1. PR番号と **HEAD SHA・ベースSHA** を照合する。変更があれば差分を取り直す。
2. PRの変更ファイルと原稿の要約・本文・別名・出典・関連リンクを確認する。
3. 各用語の一次資料を実際に開き、**主張の根拠箇所と適用日**を照合する。HTTP 200だけでは根拠を確認した扱いにしない。
4. 誤りや言い過ぎ、検索やSEOへの副作用を確認し、必要な修正をファイル単位で記録する。
5. 法令を扱う箇所は法務・専門家の判断を別に受ける。編集レビューの合格で代用しない。
6. 修正後の**最終HEAD**で差分・検証・必須CIを再確認する。
7. 実際にレビューした担当者が、氏名・確認日時・SHA・判定を記入する。AIはチェック欄や署名欄に記入しない。
8. 公開・Draft解除・マージは、それぞれ別途承認が必要。レビュー完了だけでは許可にならない。

## 1. 今回の確認対象
- PR： https://github.com/ateliestatea-bot/omochix/pull/110
- ベース：`integrate/web2`、`f95b6c5189f0b50dfea6f79b6766f0b9ac07a8bc`
- 原稿の確認対象HEAD：`74f9a1953d9a0285aba4f10111c4b4f8f28197ce`
- 対象範囲：用語JSON 6ファイル＋監査記録 `docs/web2/seo/qa/2026-12-03-wave2-precision-precheck.md`
- PR #106と#109の変更は含めない。両PRは独立したDraft。

### AI・CIによる事前検証（人間レビューではない）
- 確認対象HEADのGitHub Actions：Integration gate／CI policy／Labs PHP 8.1・8.3／Industry Hub PHP 8.1・8.3／Tests PHP 8.1・8.3の **8/8ジョブ PASS**。
- Testsログ：`tests/glossary/run.php` **710/710 PASS**、`tests/glossary/theme.php` **149/149 PASS**。
- 上記結果は原稿の法的妥当性や専門家承認を保証しない。

## 2. 用語別の確認内容

| 用語（ファイル名） | 担当者に確認してほしい事項 | 主な参照資料 | 人間の判定 |
| --- | --- | --- | --- |
| API（`api.json`） | 「AI API」はAPI全般の同義語ではないため、別名から除外してよいか。本文の活用例は保持できているか。 | [MDN API](https://developer.mozilla.org/en-US/docs/Glossary/API) | 未確認 |
| ベクトルデータベース（`vector-database.json`） | 「ベクトル検索」は機能名でありDBそのものとは異なる。別名削除で検索導線を不当に失わないか。 | [pgvector](https://github.com/pgvector/pgvector) | 未確認 |
| AIエージェント（`ai-agent.json`） | 意味が広い「エージェント」を削除し、「LLMエージェント」は維持する変更が適切か。 | [Anthropic：Building effective agents](https://www.anthropic.com/research/building-effective-agents) | 未確認 |
| 音声認識（`speech-recognition.json`） | 「文字起こし」を用途・成果として扱い、同義語から外す判断は適切か。本文から用途説明が消えていないか。 | [Whisper論文](https://arxiv.org/abs/2212.04356) | 未確認 |
| Chain-of-Thought（`chain-of-thought.json`） | 出力された推論説明とモデル内部の計算過程を区別できているか。論文の主張を越える一般化がないか。 | [原論文](https://arxiv.org/abs/2201.11903)、[Google ML用語集](https://developers.google.com/machine-learning/glossary/generative) | 未確認 |
| ヒューマン・イン・ザ・ループ（`human-in-the-loop.json`） | EU AI法第14条の義務の対象と適用日（附属書III：2027-12-02、附属書I：2028-08-02）、90日再確認間隔の妥当性を法務担当者が確認すること。 | [EU AI法第14条](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14)、[EU法統合版](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727)、[改正規則](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:L_202601744) | 法務確認待ち |

## 3. 人間レビューのチェック欄（AIは未記入のまま維持）
- [ ] PR #110のHEAD・ベース・7ファイルの差分に相違がない
- [ ] 6語の本文、要約、別名、出典、関連リンクを実際に読んだ
- [ ] 参照資料を開き、重要な記述と根拠箇所を照合した
- [ ] 別名の削除後も検索・関連導線に重大な問題がない
- [ ] CoTの説明が、内部処理を観察したかのような誤解を生まない
- [ ] EU AI法の条文・適用日・対象者について法務担当者の判断を得た
- [ ] 日本語の読みやすさ、SEO意図、初心者への伝わり方を確認した
- [ ] 必要な修正と最終HEADでの再テストを確認した
- [ ] 公開可／修正要／保留の判定を、人間の担当者が記録した

## 4. 人間による判定記録（空欄）
| 項目 | 担当者が記入 |
| --- | --- |
| レビュー担当者氏名 | |
| レビュー実施日（JST） | |
| 確認したHEAD SHA | |
| 問題点・対象ファイル・行番号 | |
| 法務担当者氏名・確認日・見解 | |
| 最終判定（公開可／修正要／保留） | |

**運用上の制約**：この資料によって`approval/`ファイルの更新、Draft解除、マージ、本番公開、公開フラグの切替は承認されない。人間レビューは **0/50** のままである。
