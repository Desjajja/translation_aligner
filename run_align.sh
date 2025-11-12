#!/bin/bash
# 翻译对齐工具使用脚本

# 检查参数数量
if [ $# -lt 2 ]; then
    echo "使用方法: $0 <原文> <译文> [翻译首句]"
    echo "示例: $0 '这是一个测试句子。这是第二句。' 'This is a test sentence. This is the second sentence.'"
    echo ""
    echo "请确保litellm proxy正在运行:"
    echo "  1. 启动proxy: ./start_proxy.sh"
    echo "  2. 然后运行此脚本"
    exit 1
fi

# 检查litellm proxy是否正在运行
if ! nc -z localhost 4000; then
    echo "错误: litellm proxy未运行"
    echo "请先启动proxy: ./start_proxy.sh"
    exit 1
fi

# 使用uv运行翻译对齐工具
if [ $# -eq 3 ]; then
    uv run python translation_align.py "$1" "$2" "$3"
else
    uv run python translation_align.py "$1" "$2"
fi