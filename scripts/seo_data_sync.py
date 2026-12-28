#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-28 停用（董事长批：停掉 GitHub workflow，改本地取数）。
# 原取数逻辑保留在 scripts/seo_data_sync.py.bak-20261228；这里直接退出，
# 让工作流空跑成功、不提交任何数据。本地由 ops/liangcai-seo-fetch-weekly.sh 出 summary。
import sys
print("[DISABLED 2026-12-28] SEO Data Sync 已停用：改由 /home/node/clawd/ops/liangcai-seo-fetch-weekly.sh 本地取数。")
sys.exit(0)

