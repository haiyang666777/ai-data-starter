# ai-data-starter

> AI / 数据方向项目脚手架：规范目录结构、依赖清单与开箱即用的探索性数据分析（EDA）示例。

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Code style: PEP8](https://img.shields.io/badge/Code%20style-PEP8-blue?style=flat-square)](https://peps.python.org/pep-0008/)

## 目录结构

```text
ai-data-starter/
├── README.md            # 项目说明
├── LICENSE              # MIT 许可证
├── requirements.txt     # 基础依赖
├── .gitignore           # 忽略规则
├── data/                # 原始与处理后的数据（默认不提交大数据文件）
├── notebooks/           # Jupyter 探索与实验记录
├── models/              # 训练产物与模型文件
├── examples/            # 示例数据
│   └── sample_data.csv
└── src/
    └── eda.py           # 命令行 EDA 小工具
```

## 快速开始

```bash
# 1. 创建虚拟环境（可选但推荐）
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行示例 EDA
python src/eda.py examples/sample_data.csv
```

运行后会输出数据规模、字段类型、缺失值统计以及数值字段的描述性统计。

## 使用建议

- 把真实数据放入 `data/`，大文件与敏感数据不要提交到 Git
- 探索过程记录在 `notebooks/`，稳定逻辑沉淀到 `src/`
- 每新增一个实验，在 `README.md` 的「实验记录」中补充结论与复现命令

## 实验记录

| 日期 | 实验内容 | 结论 |
| :--- | :--- | :--- |
| - | 待补充 | - |

## License

[MIT](LICENSE) © 2026 haiyang666777
