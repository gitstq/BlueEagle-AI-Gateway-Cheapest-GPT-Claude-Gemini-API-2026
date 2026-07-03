/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
 * 官方网站: https://ahg.codes
 * Base URL: https://ahg.codes/v1
 */

import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',           // 替换为你的蓝鹰API Key
  baseURL: 'https://ahg.codes/v1'   // 蓝鹰API地址
});

// 基础对话
async function basicChat() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: '你是一个有帮助的AI助手。' },
      { role: 'user', content: '你好，请介绍一下蓝鹰AI网关的优势。' }
    ]
  });

  console.log('回复:', response.choices[0].message.content);
  console.log('Token消耗:', response.usage);
}

// 流式响应
async function streamingChat() {
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: '用JavaScript写一个防抖函数' }
    ],
    stream: true
  });

  process.stdout.write('流式回复: ');
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log();
}

// Claude模型调用
async function claudeChat() {
  const response = await client.chat.completions.create({
    model: 'claude-4-sonnet',
    messages: [
      { role: 'user', content: '解释什么是微服务架构' }
    ]
  });

  console.log('Claude回复:', response.choices[0].message.content);
}

// 运行示例
// basicChat().catch(console.error);
// streamingChat().catch(console.error);
// claudeChat().catch(console.error);

console.log('蓝鹰AI网关 Node.js SDK 调用示例');
console.log('官方网站: https://ahg.codes');
console.log('注册即送免费测试额度: https://ahg.codes');
