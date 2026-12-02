# 基于机器学习的中国东部地区碳减排潜力评估与政策情景模拟研究

[打开公开课程成果页](https://w1736518226.github.io/carbon-reduction-platform/) · [打开完整交互应用](https://urlsqpkbhzcvau3fablpdc.streamlit.app/?embed=true)

本项目提供省级碳排放数据分析、机器学习预测、SHAP 特征解释和政策情景模拟。课程成果页支持按地区交互查看历史排放和碳强度，完整应用通过 Streamlit 运行。

## 源文件与制作说明

| 文件 | 用途 |
| --- | --- |
| `app.py` | Streamlit 入口，包含数据管理、历史分析、模型验证、SHAP 和情景模拟 |
| `data/east_china_carbon_data.xlsx` | 项目配套的东部十个省级地区 2011—2023 年度数据 |
| `docs/index.html` | GitHub Pages 课程成果页与历史数据交互展示 |
| `docs/data.js` | 成果页使用的地区、年份、碳排放量和 GDP 数据，来自配套表 |
| `requirements.txt`、`packages.txt` | Python 依赖和云环境使用的 Linux 系统依赖 |

制作流程分为四步。首先整理省级年度数据，统一字段并检查缺失、重复与覆盖。其次比较线性回归、随机森林与 XGBoost，按年份划分训练集和测试集，并做逐年扩展窗口验证。随后用 SHAP 查看随机森林的特征贡献。最后在同一批测试记录上调整能源消费和产业占比，比较模型预测排放的差值。

能源消费调整使用百分比，产业占比调整使用百分点。情景结果取决于模型、样本及输入假设。复核产业结构单项情景时，应检查实际输入改变量是否符合界面设定。

## 本地运行

使用 Python 3.12，在仓库目录安装依赖并启动应用。

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

进入“数据管理”载入配套表，再进入“减排潜力评估”训练模型。完成训练后，在“政策情景模拟”选择模型并设置滑块。AI 智能报告使用可选的 DeepSeek API，密钥通过 Streamlit Secrets 的 `DEEPSEEK_API_KEY` 配置。

## 在线发布

GitHub Pages 的发布源为 `main` 分支的 `/docs`。完整应用在 Streamlit Community Cloud 中选择本仓库的 `main` 分支和 `app.py` 作为入口。
