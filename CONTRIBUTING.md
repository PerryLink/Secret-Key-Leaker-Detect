# Contributing to Secret Key Leaker Detect

## Project Status / 项目状态

This is a personal project currently maintained by [@PerryLink](https://github.com/PerryLink). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

这是一个个人项目，目前由 [@PerryLink](https://github.com/PerryLink) 维护。虽然欢迎贡献，但请注意这个项目主要由一个人开发和维护。

---

## Reporting Issues / 报告问题

If you find a bug or have a feature request, please open an issue on GitHub with:

如果你发现了 bug 或有功能请求，请在 GitHub 上提交 issue，并包含：

- A clear description of the problem / 问题的清晰描述
- Steps to reproduce (for bugs) / 重现步骤（针对 bug）
- Expected vs actual behavior / 期望行为 vs 实际行为
- Your environment (Python version, OS) / 你的环境（Python 版本、操作系统）

---

## Development Setup / 开发环境搭建

### Prerequisites / 前置要求

- Python 3.8 or higher / Python 3.8 或更高版本
- pip package manager / pip 包管理器

### Setup Steps / 搭建步骤

1. Clone the repository / 克隆仓库:
```bash
git clone https://github.com/PerryLink/secret-key-leaker-detect.git
cd secret-key-leaker-detect
```

2. Install dependencies / 安装依赖:
```bash
pip install -e .
pip install pytest  # For testing / 用于测试
```

3. Run tests to verify setup / 运行测试验证安装:
```bash
python -m pytest -v
```

---

## Code Standards / 代码规范

This project follows **PEP 8** Python coding standards:

本项目遵循 **PEP 8** Python 编码规范：

- Use 4 spaces for indentation / 使用 4 个空格缩进
- Maximum line length: 100 characters / 最大行长度：100 字符
- Use descriptive variable names / 使用描述性变量名
- Add docstrings for classes and functions / 为类和函数添加文档字符串
- Write unit tests for new features / 为新功能编写单元测试

### Testing / 测试

All new features and bug fixes should include tests:

所有新功能和 bug 修复都应包含测试：

```bash
# Run all tests / 运行所有测试
python -m pytest -v

# Run with coverage / 运行并查看覆盖率
python -m pytest --cov
```

---

## Pull Request Process / 提交 Pull Request 流程

1. **Fork the repository** / **Fork 仓库**
   - Click the "Fork" button on GitHub / 在 GitHub 上点击 "Fork" 按钮

2. **Create a feature branch** / **创建功能分支**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes** / **进行修改**
   - Follow code standards / 遵循代码规范
   - Add tests for new functionality / 为新功能添加测试
   - Ensure all tests pass / 确保所有测试通过

4. **Commit your changes** / **提交修改**
   ```bash
   git add .
   git commit -m "Add feature: description of your changes"
   ```

5. **Push to your fork** / **推送到你的 fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request** / **创建 Pull Request**
   - Go to the original repository / 访问原始仓库
   - Click "New Pull Request" / 点击 "New Pull Request"
   - Provide a clear description of your changes / 提供清晰的修改描述
   - Reference any related issues / 引用相关的 issue

### PR Requirements / PR 要求

- All tests must pass / 所有测试必须通过
- Code must follow PEP 8 standards / 代码必须遵循 PEP 8 规范
- Include tests for new features / 包含新功能的测试
- Update documentation if needed / 如需要则更新文档

---

## Questions? / 有问题？

Feel free to open an issue for any questions or discussions.

欢迎提交 issue 进行任何问题讨论。

---

## License / 许可证

By contributing, you agree that your contributions will be licensed under the Apache License 2.0.

通过贡献，你同意你的贡献将在 Apache License 2.0 下授权。
