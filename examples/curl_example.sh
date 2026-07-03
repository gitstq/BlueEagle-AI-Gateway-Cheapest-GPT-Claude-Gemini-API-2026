#!/bin/bash
# ============================================
# 蓝鹰AI网关 (BlueEagle AI Gateway) - cURL 调用示例
# 官方网站: https://ahg.codes
# Base URL: https://ahg.codes/v1
# ============================================

# 替换为你的蓝鹰API Key
API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"

echo "=========================================="
echo "蓝鹰AI网关 cURL 调用示例"
echo "官方网站: https://ahg.codes"
echo "=========================================="
echo ""

# 1. GPT-4o 基础对话
echo "--- 1. GPT-4o 基础对话 ---"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "Hello, BlueEagle AI Gateway!"
      }
    ]
  }' | python3 -m json.tool 2>/dev/null || echo "需要安装 python3 来格式化JSON输出"
echo ""

# 2. Claude 4 Sonnet 调用
echo "--- 2. Claude 4 Sonnet 对话 ---"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {
        "role": "user",
        "content": "Explain quantum computing in simple terms"
      }
    ]
  }' | python3 -m json.tool 2>/dev/null
echo ""

# 3. 流式响应
echo "--- 3. GPT-4o 流式响应 ---"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "用一句话描述人工智能的未来"
      }
    ],
    "stream": true
  }'
echo ""

# 4. 查看可用模型列表
echo ""
echo "--- 4. 查看可用模型列表 ---"
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null
echo ""

echo "注册即送免费测试额度: https://ahg.codes"
