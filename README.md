# 体験プログラム 運営ダッシュボード（東京山側DMC）

Shopify(mt-tokyo.com)の自社販売プログラムの **運営ダッシュボード**。
第三者アプリ不使用＝ **Shopify ＋ 自前スクリプト ＋ Claude** のみで構築。

- `index.html` … ダッシュボード本体（`data.json` を読んで表示）
- `data.json` … Shopifyから取得した実データ（商品・在庫・開催日・価格・公開状態）
- `fetch_data.sh` / `build_data.py` … データ取得・整形スクリプト（要 `~/.dmc_shopify_token`）

## 更新方法
```
./fetch_data.sh   # data.json を最新化
git add data.json && git commit -m "update data" && git push
```
GitHub Pages が自動で反映。定期ジョブ(cron/launchd)で無人更新も可能。

## メモ
- 注文/予約者(個人情報)は取得していない（トークンに read_orders 権限なし・公開ページのため）。
- 予約数・参加者一覧は read_orders 権限追加でこの画面に差し込み可能。
