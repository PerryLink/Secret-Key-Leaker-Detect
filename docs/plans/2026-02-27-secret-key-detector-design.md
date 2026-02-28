# Secret Key Leaker Detect - 设计文档

**日期:** 2026-02-27
**项目:** secret-key-leaker-detect
**版本:** 1.0

## 1. 项目概述

### 核心目标
在 AI 流式输出过程中实时检测并拦截敏感密钥(如 AWS Key、OpenAI API Key)的泄露,防止训练数据中的密钥被意外输出。

### 目标用户
- Python 开发者
- CLI 工具用户
- 需要集成密钥检测功能的 AI 应用开发者

### 核心痛点
AI 模型可能会将训练数据中包含的敏感密钥(AWS Key、数据库密码等)在流式输出时泄露出来,造成安全风险。

## 2. 技术方案

### 2.1 实现方案选择
**选定方案:** 生成器包装器模式

**理由:**
- 同时支持 Python 库和 CLI 使用
- 可以包装任何流式输出,不限于特定 AI 服务
- 实时检测,性能开销小
- 代码逻辑清晰,易于维护和扩展

### 2.2 核心组件

#### SecretDetector 类
```python
class SecretDetector:
    def __init__(self):
        self.patterns = [
            r'sk-[a-zA-Z0-9]{20,}',  # OpenAI/AWS 密钥
        ]
        self.buffer_size = 100  # 滑动窗口大小

    def wrap(self, stream):
        """包装流式输出,逐块检测密钥"""
        buffer = ""
        for chunk in stream:
            buffer += chunk
            if self._detect(buffer):
                raise SecretLeakException("[CENSORED]")
            yield chunk
            buffer = buffer[-self.buffer_size:]
```

**工作原理:**
1. 维护 100 字符的滑动窗口缓冲区
2. 每次新增内容后立即正则匹配
3. 匹配成功立即抛出异常,中断流
4. 缓冲区处理跨块边界的密钥

#### SecretLeakException 异常
- 继承自 `Exception`
- 包含红色 `[CENSORED]` 消息
- 使用 Rich 库渲染红色文本

### 2.3 密钥检测模式

**内置模式:**
- OpenAI/AWS 密钥: `sk-[a-zA-Z0-9]{20,}`

**检测策略:**
- 实时流式检测
- 立即中断并显示 `[CENSORED]`

## 3. 项目结构

```
secret-key-leaker-detect/
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── publish.yml
├── src/
│   └── secret_key_leaker_detect/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── core.py          # SecretDetector 核心逻辑
│       └── exceptions.py    # SecretLeakException
├── tests/
│   └── test_detector.py
├── docs/
│   └── plans/
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── poetry.lock
```

## 4. 使用方式

### 4.1 作为 Python 库
```python
from secret_key_leaker_detect import SecretDetector

detector = SecretDetector()
try:
    for chunk in detector.wrap(openai_stream):
        print(chunk)
except SecretLeakException as e:
    print(e)  # 显示红色 [CENSORED]
```

### 4.2 作为 CLI 工具
```bash
# 从文件读取
secret-key-leaker-detect --input stream.txt

# 从标准输入读取
cat stream.txt | secret-key-leaker-detect
```

## 5. 技术栈

- **Python 版本:** 3.8+
- **核心依赖:**
  - Rich: 终端彩色输出
- **开发工具:**
  - Poetry: 依赖管理
  - pytest: 测试框架

## 6. 视觉效果

当检测到密钥泄露时:
```
AI 正在输出: "Your API key is sk-abc123..."
                                    ↓
                            [CENSORED] (红色)
                            流立即中断
```

## 7. 异常处理

- 检测到密钥: 抛出 `SecretLeakException`,中断流
- 无效输入: 抛出 `ValueError`
- 其他错误: 使用 Rich 提供友好的错误提示

## 8. 测试策略

- 单元测试: 测试密钥检测逻辑
- 集成测试: 测试流式包装功能
- 边界测试: 测试跨块边界的密钥检测

## 9. MVP 范围

**包含功能:**
- 实时流式密钥检测
- 支持 Python 库和 CLI
- 内置 OpenAI/AWS 密钥模式
- 红色 `[CENSORED]` 视觉效果

**不包含功能:**
- 图形界面
- 配置文件持久化
- 自定义正则模式
- 多语言支持

## 10. 后续扩展

- 支持更多密钥类型(GitHub Token, 数据库连接串等)
- 支持自定义正则模式
- 添加日志记录功能
- 支持配置文件
