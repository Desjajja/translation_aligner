#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import argparse
import openai
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def get_openai_client():
    """获取OpenAI客户端实例"""
    # 使用litellm代理
    client = openai.OpenAI(
        api_key="sk-1234567890abcdef",  # 使用proxy.yaml中设置的master_key
        base_url="http://localhost:4000"  # litellm proxy端口
    )
    
    return client

def create_prompt(source_text, target_text):
    """创建发送给LLM的prompt"""
    with open("prompts/extract.md", "r", encoding="utf-8") as f:
        template = f.read()
    
    prompt = template.format(source_text=source_text, target_text=target_text)
    
    return prompt

def extract_first_sentence(source_text, target_text, translated_first=None):
    """
    使用OpenAI API从原文和译文中提取第一句语义完整的句子
    
    Args:
        source_text (str): 原文
        target_text (str): 译文
        translated_first (str): 翻译首句（可选，用于验证）
        
    Returns:
        dict: 包含提取结果的字典
    """
    # 错误情况检查
    if not source_text or not target_text:
        return {
            "status": "error",
            "error_code": "E004",
            "message": "输入为空或格式错误"
        }
    
    try:
        # 获取OpenAI客户端
        client = get_openai_client()
        
        # 创建prompt
        prompt = create_prompt(source_text, target_text)
        
        # 调用OpenAI API
        response = client.chat.completions.create(
            model="agent_translation_matcher",
            messages=[
                {"role": "system", "content": "你是一个专业的翻译对齐助手。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=500
        )
        
        # 解析响应
        result_text = response.choices[0].message.content.strip() # type: ignore
        
        # 尝试解析JSON
        try:
            result = json.loads(result_text)
        except json.JSONDecodeError:
            # 如果不是有效的JSON，返回错误
            result = {
                "status": "error",
                "error_code": "E003",
                "message": "LLM返回格式错误"
            }
        
        # 如果提供了翻译首句，进行验证
        if translated_first and result.get("status") == "success":
            if translated_first.strip() != result["data"]["translation"].strip(): # type: ignore
                result = {
                    "status": "error",
                    "error_code": "E003",
                    "message": "原文和译文无法对齐匹配"
                }
        
        return result
        
    except Exception as e:
        return {
            "status": "error",
            "error_code": "E003",
            "message": f"API调用失败: {str(e)}"
        }

def main():
    """主函数"""
    # parser = argparse.ArgumentParser(description="翻译对齐工具")
    # parser.add_argument("source", help="原文")
    # parser.add_argument("target", help="译文")
    # parser.add_argument("translated_first", nargs="?", help="翻译首句（可选）")
    
    # args = parser.parse_args()
    
    # result = extract_first_sentence(args.source, args.target, args.translated_first)
    source = "味所入；酸入肝，辛入肺，苦入心，咸入肾，甘入脾，是谓五入。"
    target = """The flavors enter the body as follows: sour enters the liver, pungent enters the lungs, bitter enters the heart, salty enters the kidneys, and sweet enters the spleen; these are called the five entry points.
Diseases caused by Qi: the heart causes belching, the lungs cause coughing, the liver causes speech problems, the spleen causes swallowing problems, the kidneys cause yawning and sneezing, the stomach causes belching and fear due to rebellious Qi, the large and small intestines cause diarrhea, the lower abdomen causes water retention, the bladder causes urinary retention, and incontinence due to uncontrolled urination. The gallbladder causes anger. These are called the five diseases."""
    translated_first = ""

    result = extract_first_sentence(source, target, translated_first)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()