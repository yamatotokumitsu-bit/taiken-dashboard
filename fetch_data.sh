#!/usr/bin/env bash
# 体験プログラム運営ダッシュボード用データ取得
# Shopify Admin API から tag:taiken-mass の商品・在庫・開催日を取得し data.json を生成。
# 個人情報(注文/顧客)は取得しない。再実行→commit で最新化。
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
API="https://tokyo-yamagawa-dmc.myshopify.com/admin/api/2026-04/graphql.json"
TOKEN="$(cat "$HOME/.dmc_shopify_token")"
Q='{"query":"query{products(first:100,query:\"tag:taiken-mass\"){edges{node{id title handle status onlineStoreUrl featuredImage{url} variants(first:1){edges{node{price inventoryQuantity}}}}}}}"}'
curl -s -X POST "$API" -H "X-Shopify-Access-Token: $TOKEN" -H "Content-Type: application/json" -d "$Q" > "$DIR/raw.json"
python3 "$DIR/build_data.py"
echo "data.json updated."
