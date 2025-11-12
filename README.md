# 翻译对齐工具

这是一个使用litellm proxy代理LLM API的工具，用于从原文和译文中提取第一句语义完整的句子及其对应的翻译。

## 功能特点

- 使用litellm proxy代理DeepSeek模型进行智能句子提取和对齐
- 支持验证翻译首句是否与提取的译文匹配
- 使用JSON格式返回结果
- 使用uv管理Python环境和依赖

## 安装和使用

### 环境要求

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) 包管理器

### 安装依赖

```bash
uv add openai python-dotenv litellm
```

### 配置litellm proxy

配置文件 `proxy.yaml` 已经创建，其中包含以下设置：
- 模型名称: agent_translation_matcher
- 模型类型: deepseek-chat
- API密钥: sk-a2f40ce0ac4f48a8a60cdd8ac759e8ea

### 启动litellm proxy

```bash
./start_proxy.sh
```

这将启动litellm proxy服务器，监听端口4000。

### 直接运行

确保litellm proxy正在运行后，执行以下命令：

```bash
uv run python translation_align.py <原文> <译文> [翻译首句]
```

### 使用脚本运行

```bash
./run_align.sh <原文> <译文> [翻译首句]
```

## 参数说明

1. 原文：源文本内容
2. 译文：翻译后的文本内容
3. 翻译首句（可选）：译文中的第一句（用于验证）

## 返回格式

成功情况：
```json
{
  "status": "success",
  "data": {
    "origin": "原文中第一句语义完整的句子",
    "translation": "对应译文中的句子"
  }
}
```

错误情况：
```json
{
  "status": "error",
  "error_code": "错误码",
  "message": "错误描述"
}
```

## 错误码定义

- E001: 原文不完整或无法识别完整句子
- E002: 译文不完整或无法识别完整句子
- E003: 原文和译文无法对齐匹配
- E004: 输入为空或格式错误