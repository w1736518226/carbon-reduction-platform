import streamlit as st
# =========================
# 1. 页面基础设置
# =========================
st.set_page_config(
    page_title="东部地区碳减排智能决策平台",
    page_icon="🌱",
    layout="wide"
)

PROVINCES = [
    "北京", "天津", "河北", "上海", "江苏",
    "浙江", "福建", "山东", "广东", "海南"
]

st.markdown("""
<style>
:root {
    --navy: #173B57;
    --navy-deep: #102A43;
    --blue: #2878D0;
    --blue-hover: #1F65B5;
    --blue-soft: #EAF3FC;
    --page: #F4F7FB;
    --surface: #FFFFFF;
    --ink: #26384B;
    --muted: #718096;
    --line: #E2EAF2;
    --shadow: 0 5px 18px rgba(24, 50, 76, 0.055);
}

/* 基础字体与背景 */
html, body, [class*="css"] {
    font-family: "Microsoft YaHei", "PingFang SC", "Segoe UI", sans-serif;
}
.stApp, [data-testid="stAppViewContainer"] {
    background: var(--page);
    color: var(--ink);
}
[data-testid="stHeader"] {
    background: rgba(244,247,251,0.96);
}
.block-container {
    max-width: 1460px;
    padding: 2rem 2.25rem 3.2rem;
}

/* 标题与正文层级 */
h1, h2, h3 {
    color: var(--navy-deep) !important;
    letter-spacing: -0.35px;
}
h1 {
    font-size: 2rem !important;
    font-weight: 800 !important;
    line-height: 1.35 !important;
}
h2 {
    font-size: 1.48rem !important;
    font-weight: 750 !important;
}
h3 {
    font-size: 1.16rem !important;
    font-weight: 700 !important;
}
p, li, label {
    color: var(--ink);
    line-height: 1.72;
}
[data-testid="stCaptionContainer"] {
    color: var(--muted) !important;
    font-size: 0.9rem;
}

/* 侧边栏底色与品牌区 */
[data-testid="stSidebar"] {
    background: linear-gradient(165deg, #173F5E 0%, #102F49 55%, #0D263C 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}
[data-testid="stSidebar"] > div:first-child {
    background: transparent;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    color: #F5F9FD !important;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #C6D7E7 !important;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(222,237,250,0.22) !important;
    margin: 1.2rem 0;
}

/* 侧边栏导航：更清晰的选中与悬停状态 */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #EAF2F9 !important;
    font-size: 0.95rem;
    font-weight: 600;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] {
    gap: 7px;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radio"] {
    border-radius: 10px;
    padding: 8px 10px;
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.075);
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radio"]:hover {
    background: rgba(255,255,255,0.13);
    border-color: rgba(255,255,255,0.22);
}

/* 主区域指标卡片 */
[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 15px;
    padding: 18px 20px;
    min-height: 112px;
    box-shadow: var(--shadow);
}
[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-weight: 650;
    font-size: 0.9rem;
}
[data-testid="stMetricValue"] {
    color: var(--navy-deep) !important;
    font-size: 1.8rem;
    font-weight: 780;
}
[data-testid="stMetricDelta"] {
    font-weight: 600;
}

/* 主按钮与下载按钮 */
.stButton > button, .stDownloadButton > button {
    border-radius: 10px;
    min-height: 2.65rem;
    padding: 0.45rem 1rem;
    font-weight: 650;
    transition: all 0.18s ease;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #3285D8 0%, #2168B8 100%);
    color: #FFFFFF !important;
    border: 0;
    box-shadow: 0 3px 10px rgba(40,120,208,0.18);
}
.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #2876C8 0%, #1B579D 100%);
    transform: translateY(-1px);
    box-shadow: 0 6px 15px rgba(40,120,208,0.24);
}
.stDownloadButton > button {
    background: #FFFFFF;
    color: #1F65B5 !important;
    border: 1px solid #BCD2E8;
}
.stDownloadButton > button:hover {
    background: var(--blue-soft);
    border-color: var(--blue);
}

/* 输入框、下拉菜单、文本框 */
[data-baseweb="input"] > div,
[data-baseweb="select"] > div,
[data-baseweb="textarea"] > div {
    border-radius: 9px;
    border-color: #CBD7E3;
    background: #FFFFFF;
}
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    color: var(--ink);
}
[data-baseweb="input"] > div:focus-within,
[data-baseweb="textarea"] > div:focus-within {
    border-color: var(--blue);
    box-shadow: 0 0 0 1px var(--blue);
}

/* 表格、提示框、展开面板 */
[data-testid="stDataFrame"], [data-testid="stTable"] {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 12px;
    overflow: hidden;
}
[data-testid="stAlert"] {
    border-radius: 11px;
}
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(24,50,76,0.025);
}
[data-testid="stExpander"] summary {
    font-weight: 650;
}

/* 图表容器与文件上传区 */
[data-testid="stPlotlyChart"], [data-testid="stPyplot"] {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 8px;
    box-shadow: 0 4px 15px rgba(24,50,76,0.04);
}
[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px dashed #AFC5DA;
    border-radius: 12px;
    padding: 10px;
}

/* 分隔线与页脚 */
hr {
    border-color: var(--line);
    margin: 1.35rem 0;
}
footer { visibility: hidden; }

/* 小屏幕适配 */
@media (max-width: 768px) {
    .block-container {
        padding: 1.15rem 1rem 2rem;
    }
    h1 { font-size: 1.55rem !important; }
    [data-testid="stMetric"] {
        padding: 14px;
        min-height: 96px;
    }
}
</style>
""", unsafe_allow_html=True)

# =========================
# 2. 标题与导航
# =========================
st.sidebar.title("🌱 碳减排智能平台")
st.sidebar.caption("区域碳减排潜力评估与政策模拟")

page = st.sidebar.radio(
    "系统功能导航",
    [
        "系统首页",
        "数据管理",
        "碳排放分析",
        "减排潜力评估",
        "政策情景模拟",
        "AI智能报告"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("**研究区域**")

# 使用自定义HTML卡片，明确指定文字与背景颜色，避免浅色背景白字
st.sidebar.markdown(
    """
    <div style="
        background: linear-gradient(135deg, #244F70 0%, #1C405D 100%);
        border: 1px solid rgba(219, 234, 254, 0.28);
        border-left: 4px solid #69B7FF;
        border-radius: 12px;
        padding: 14px 15px;
        margin: 6px 0 12px 0;
        box-shadow: 0 5px 16px rgba(3, 15, 28, 0.16);
    ">
        <div style="
            color: #FFFFFF;
            font-size: 16px;
            font-weight: 700;
            line-height: 1.5;
            letter-spacing: 0.2px;
        ">东部地区 · 10个省级地区</div>
        <div style="
            color: #DCEBFA;
            font-size: 12px;
            margin-top: 4px;
            line-height: 1.5;
        ">研究范围</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div style="
        color: #F0F6FC;
        font-size: 14px;
        line-height: 2.0;
        letter-spacing: 0.2px;
        padding: 2px 2px 8px 2px;
    ">
        北京、天津、河北、上海、江苏、浙江、福建、山东、广东、海南
    </div>
    """,
    unsafe_allow_html=True
)

# =========================
# 3. 数据处理
# =========================
if "carbon_data" not in st.session_state:
    st.session_state.carbon_data = None

df = st.session_state.carbon_data

column_mapping = {
    "省份": "province",
    "年份": "year",
    "碳排放量CO2（万吨）": "emissions",
    "实际地区生产总值（亿元）": "gdp",
    "常住人口(万人)": "population",
    "第二产业占比(%)": "secondary_share",
    "第三产业占比(%)": "tertiary_share",
    "城镇化率(%)": "urbanization",
    "能源消费总量(万吨标准煤)": "energy_consumption"
}

# =========================
# 4. 系统首页
# =========================
if page == "系统首页":

    st.title("🌱 东部地区碳减排智能决策平台")
    st.caption(
        "REGIONAL CARBON REDUCTION INTELLIGENCE PLATFORM"
    )

    st.markdown(
        "基于机器学习与数据分析的区域碳排放预测、"
        "减排潜力评估及政策情景模拟系统。"
    )

    st.divider()

    if df is not None:
        st.success("已加载研究数据")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("研究地区", "10个")
        col2.metric("数据年份", f"{df['year'].min()}—{df['year'].max()}"
                    if "year" in df.columns else "待完善")
        col3.metric("样本数量", f"{len(df)}")
        col4.metric("数据状态", "已导入")

        if "emissions" in df.columns:
            import plotly.express as px

            st.subheader("碳排放总体趋势")

            trend = df.groupby("year")["emissions"].sum().reset_index()

            fig = px.line(
                trend,
                x="year",
                y="emissions",
                markers=True,
                title="东部地区碳排放总量变化趋势"
            )
            st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("当前尚未导入真实研究数据。请先进入「数据管理」模块上传数据。")

        col1, col2, col3 = st.columns(3)
        col1.metric("研究地区", "10个")
        col2.metric("研究对象", "碳排放")
        col3.metric("核心功能", "政策模拟")

        st.subheader("系统功能")
        a, b, c = st.columns(3)

        a.markdown("### 📊 碳排放分析")
        a.write("分析东部地区碳排放变化趋势及省际差异。")

        b.markdown("### 🤖 智能评估")
        b.write("利用机器学习方法识别碳排放影响因素。")

        c.markdown("### 🎯 政策模拟")
        c.write("比较不同低碳政策情景下的模型预测结果。")

# =========================
# 5. 数据管理
# =========================
elif page == "数据管理":
    import pandas as pd

    st.title("📁 数据管理中心")
    st.caption("东部地区碳排放数据导入、预览与质量检查")

    # 初始化数据状态
    if "carbon_data" not in st.session_state:
        st.session_state.carbon_data = None

    # 项目内置 Excel 数据路径
    from pathlib import Path

    DATA_PATH = Path(__file__).parent / "data" / "east_china_carbon_data.xlsx"

    # 1. 自动加载网站内置数据
    if st.session_state.carbon_data is None:
        if DATA_PATH.exists():
            try:
                raw_df = pd.read_excel(DATA_PATH)
                raw_df = raw_df.rename(columns=column_mapping)

                required = [
                    "province", "year", "emissions", "gdp",
                    "population", "secondary_share",
                    "tertiary_share", "urbanization",
                    "energy_consumption"
                ]

                missing_columns = [
                    c for c in required if c not in raw_df.columns
                ]

                if missing_columns:
                    st.error(f"内置数据缺少必要字段：{missing_columns}")
                else:
                    st.session_state.carbon_data = raw_df
                    st.success("网站内置东部地区碳排放数据加载成功！")

            except Exception as e:
                st.error(f"内置数据读取失败：{e}")
        else:
            st.warning("未找到网站内置数据，请检查 data 文件夹和 Excel 文件名。")

    # 2. 保留原来的自定义数据上传功能
    with st.expander("上传自定义 Excel 或 CSV 数据"):
        uploaded_file = st.file_uploader(
            "选择需要导入的数据文件",
            type=["xlsx", "xls", "csv"],
            key="custom_carbon_upload"
        )

        if uploaded_file is not None:
            try:
                if uploaded_file.name.endswith(".csv"):
                    raw_df = pd.read_csv(uploaded_file)
                else:
                    raw_df = pd.read_excel(uploaded_file)

                raw_df = raw_df.rename(columns=column_mapping)

                required = [
                    "province", "year", "emissions", "gdp",
                    "population", "secondary_share",
                    "tertiary_share", "urbanization",
                    "energy_consumption"
                ]

                missing_columns = [
                    c for c in required if c not in raw_df.columns
                ]

                if missing_columns:
                    st.error(f"缺少必要字段：{missing_columns}")
                else:
                    current_data = st.session_state.carbon_data
                    if current_data is None or not current_data.equals(raw_df):
                        for key in (
                            "ml_models", "ml_results", "ml_predictions", "ml_test", "ml_features",
                            "ml_train_features", "ml_test_features", "rolling_results", "shap_importance",
                            "scenario_details", "scenario_results", "scenario_parameters", "policy_grid", "ai_report",
                        ):
                            st.session_state.pop(key, None)
                        st.session_state.carbon_data = raw_df.copy()
                    st.success("自定义数据导入成功！")

            except Exception as e:
                st.error(f"文件读取失败：{e}")

    df = st.session_state.carbon_data

    if df is not None:

        st.divider()
        st.subheader("一、数据基本情况")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("观测值数量", len(df))
        col2.metric("省级地区数量", df["province"].nunique())
        col3.metric("起始年份", int(df["year"].min()))
        col4.metric("结束年份", int(df["year"].max()))

        st.subheader("二、原始数据预览")
        st.dataframe(df, use_container_width=True)

        st.download_button(
            "下载当前数据",
            df.to_csv(index=False).encode("utf-8-sig"),
            file_name="东部地区碳排放数据.csv",
            mime="text/csv"
        )

        st.divider()
        st.subheader("三、数据质量检查")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "缺失值数量",
            int(df.isnull().sum().sum())
        )

        col2.metric(
            "重复记录数量",
            int(df.duplicated().sum())
        )

        col3.metric(
            "省份年份重复数",
            int(df.duplicated(
                subset=["province", "year"]
            ).sum())
        )

        st.markdown("**各字段缺失值统计**")

        missing_table = pd.DataFrame({
            "字段名称": df.columns,
            "缺失数量": df.isnull().sum().values,
            "缺失比例(%)": (
                df.isnull().mean().values * 100
            ).round(2)
        })

        st.dataframe(
            missing_table,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("**省份—年份完整性检查**")

        expected_provinces = [
            "北京市", "天津市", "河北省", "上海市",
            "江苏省", "浙江省", "福建省", "山东省",
            "广东省", "海南省"
        ]

        actual_provinces = set(df["province"].dropna())
        missing_provinces = (
            set(expected_provinces) - actual_provinces
        )

        st.write("实际省份数量：", len(actual_provinces))

        if missing_provinces:
            st.warning(
                f"缺少以下地区：{sorted(missing_provinces)}"
            )
        else:
            st.success("东部地区10个省级地区均已覆盖")

        expected_years = set(range(2011, 2024))
        actual_years = set(
            pd.to_numeric(df["year"], errors="coerce")
            .dropna().astype(int)
        )

        missing_years = expected_years - actual_years

        if missing_years:
            st.warning(f"缺少年份：{sorted(missing_years)}")
        else:
            st.success("2011—2023年均有数据")

        # 检查每个省份的年份记录
        grid = pd.MultiIndex.from_product(
            [expected_provinces, sorted(expected_years)],
            names=["province", "year"]
        )

        existing = pd.MultiIndex.from_frame(
            df[["province", "year"]].dropna()
        )

        absent = grid.difference(existing)

        if len(absent) == 0:
            st.success("省份—年份面板结构完整")
        else:
            st.warning(f"发现 {len(absent)} 个缺失的省份—年份组合")

        st.divider()
        st.subheader("四、数值异常检查")

        numeric_columns = [
            "emissions", "gdp", "population",
            "secondary_share", "tertiary_share",
            "urbanization", "energy_consumption"
        ]

        numeric_df = df[numeric_columns].apply(
            pd.to_numeric, errors="coerce"
        )

        negative_counts = (numeric_df < 0).sum()

        st.write("各指标负值数量：")

        st.dataframe(
            negative_counts.rename("负值数量"),
            use_container_width=True
        )

        share_columns = [
            "secondary_share",
            "tertiary_share",
            "urbanization"
        ]

        range_warnings = []

        for c in share_columns:
            invalid = (
                (numeric_df[c] < 0) |
                (numeric_df[c] > 100)
            ).sum()

            if invalid > 0:
                range_warnings.append(
                    f"{c} 存在 {invalid} 个超出0—100的值"
                )

        if range_warnings:
            for warning in range_warnings:
                st.warning(warning)
        else:
            st.success("比例类指标均处于0—100范围")

        st.caption(
            "异常值检查仅用于发现可疑记录，不会自动删除或修改原始数据。"
        )

    else:
        st.info("请先上传 Excel 或 CSV 数据文件。")

# =========================
# 6. 碳排放分析
# =========================
elif page == "碳排放分析":
    import pandas as pd
    import plotly.express as px

    st.title("📊 东部地区碳排放分析")
    st.caption("基于真实统计数据的碳排放变化与区域差异分析")

    if df is None:
        st.warning("请先进入数据管理模块上传 Excel 数据。")

    else:
        # 数据准备
        analysis_df = df.copy()

        numeric_cols = [
            "year", "emissions", "gdp", "population",
            "secondary_share", "tertiary_share",
            "urbanization", "energy_consumption"
        ]

        for col in numeric_cols:
            if col in analysis_df.columns:
                analysis_df[col] = pd.to_numeric(
                    analysis_df[col], errors="coerce"
                )

        analysis_df = analysis_df.dropna(
            subset=["province", "year", "emissions", "gdp"]
        )

        # 筛选条件
        st.subheader("分析条件设置")

        col1, col2 = st.columns(2)

        min_year = int(analysis_df["year"].min())
        max_year = int(analysis_df["year"].max())

        with col1:
            year_range = st.slider(
                "选择研究年份",
                min_value=min_year,
                max_value=max_year,
                value=(min_year, max_year),
                step=1
            )

        with col2:
            province_options = sorted(
                analysis_df["province"].unique().tolist()
            )

            selected_provinces = st.multiselect(
                "选择研究地区",
                options=province_options,
                default=province_options
            )

        filtered = analysis_df[
            (analysis_df["year"] >= year_range[0]) &
            (analysis_df["year"] <= year_range[1]) &
            (analysis_df["province"].isin(selected_provinces))
        ].copy()

        if filtered.empty:
            st.warning("当前筛选条件下没有可用数据。")

        else:
            # 核心指标
            total_emissions = filtered["emissions"].sum()
            avg_emissions = filtered["emissions"].mean()

            total_gdp = filtered["gdp"].sum()

            carbon_intensity = (
                total_emissions / total_gdp
                if total_gdp != 0 else None
            )

            st.divider()
            st.subheader("一、碳排放核心指标")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "累计碳排放量",
                f"{total_emissions:,.2f} 万吨"
            )

            c2.metric(
                "样本平均碳排放量",
                f"{avg_emissions:,.2f} 万吨"
            )

            c3.metric(
                "累计GDP",
                f"{total_gdp:,.2f} 亿元"
            )

            c4.metric(
                "综合碳排放强度",
                f"{carbon_intensity:.4f} 吨/万元"
                if carbon_intensity is not None else "无法计算"
            )

            st.caption(
                "以上累计指标是所选地区和年份的样本合计；"
                "碳排放强度按累计碳排放量除以累计GDP计算。"
            )

            st.divider()

            # 1. 总量趋势
            st.subheader("二、东部地区碳排放总量变化趋势")

            trend = (
                filtered.groupby("year", as_index=False)
                ["emissions"].sum()
            )

            fig1 = px.line(
                trend,
                x="year",
                y="emissions",
                markers=True,
                title="东部地区年度碳排放总量变化",
                labels={
                    "year": "年份",
                    "emissions": "碳排放量（万吨）"
                }
            )

            fig1.update_layout(
                hovermode="x unified"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

            # 2. 省际排放比较
            st.divider()
            st.subheader("三、各省级地区碳排放总量比较")

            latest_year = int(filtered["year"].max())

            latest_data = filtered[
                filtered["year"] == latest_year
            ].copy()

            province_emissions = (
                latest_data.groupby("province", as_index=False)
                ["emissions"].sum()
                .sort_values("emissions", ascending=False)
            )

            fig2 = px.bar(
                province_emissions,
                x="province",
                y="emissions",
                color="emissions",
                text_auto=".2f",
                title=f"{latest_year}年各地区碳排放量比较",
                labels={
                    "province": "省级地区",
                    "emissions": "碳排放量（万吨）"
                }
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

            st.dataframe(
                province_emissions,
                use_container_width=True,
                hide_index=True
            )

            # 3. 碳排放强度
            st.divider()
            st.subheader("四、各省级地区碳排放强度分析")

            intensity_df = filtered.copy()

            intensity_df["carbon_intensity"] = (
                intensity_df["emissions"] /
                intensity_df["gdp"].replace(0, float("nan"))
            )

            intensity_trend = (
                intensity_df.groupby(
                    ["year", "province"], as_index=False
                )["carbon_intensity"].mean()
            )

            fig3 = px.line(
                intensity_trend,
                x="year",
                y="carbon_intensity",
                color="province",
                markers=True,
                title="各地区碳排放强度变化趋势",
                labels={
                    "year": "年份",
                    "carbon_intensity": "碳排放强度（吨/万元）",
                    "province": "省级地区"
                }
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )

            # 4. GDP与碳排放关系
            st.divider()
            st.subheader("五、经济发展与碳排放关系")

            fig4 = px.scatter(
                filtered,
                x="gdp",
                y="emissions",
                color="province",
                hover_data=["year"],
                title="GDP与碳排放量关系散点图",
                labels={
                    "gdp": "实际地区生产总值（亿元）",
                    "emissions": "碳排放量（万吨）",
                    "province": "省级地区"
                }
            )

            st.plotly_chart(
                fig4,
                use_container_width=True
            )

            st.info(
                "注意：散点图展示的是GDP与碳排放量的统计关联，"
                "不能仅凭该图判断GDP对碳排放的因果影响。"
            )

            # 数据下载
            st.divider()
            st.subheader("六、分析数据导出")

            st.download_button(
                "下载当前筛选数据",
                filtered.to_csv(
                    index=False
                ).encode("utf-8-sig"),
                file_name="东部地区碳排放分析数据.csv",
                mime="text/csv"
            )
# =========================
# 7. 减排潜力评估
# =========================
elif page == "减排潜力评估":
    import pandas as pd


    st.title("🤖 碳排放机器学习预测与SHAP解释")
    st.caption("模型比较、滚动时间验证与机器学习可解释性分析")

    if df is None:
        st.warning("请先在数据管理模块上传研究数据。")

    else:
        model_df = df.copy()

        feature_cols = [
            "year", "gdp", "population",
            "secondary_share", "tertiary_share",
            "urbanization", "energy_consumption"
        ]
        target_col = "emissions"

        required_cols = ["province", target_col] + feature_cols
        missing_cols = [
            c for c in required_cols if c not in model_df.columns
        ]

        if missing_cols:
            st.error(f"数据缺少字段：{missing_cols}")

        else:
            # 数据清理
            for col in feature_cols + [target_col]:
                model_df[col] = pd.to_numeric(
                    model_df[col], errors="coerce"
                )

            model_df["province"] = (
                model_df["province"].astype(str).str.strip()
            )

            model_df = model_df.dropna(
                subset=required_cols
            ).copy()

            model_df = model_df[model_df[target_col] > 0]
            model_df = model_df.sort_values(
                ["year", "province"]
            )

            years = sorted(model_df["year"].unique())

            if len(years) < 7:
                st.error("有效年份不足7年，暂时无法开展滚动时间验证。")

            else:
                st.subheader("一、模型数据准备")

                split_year = st.slider(
                    "选择训练集最后一年",
                    min_value=int(years[1]),
                    max_value=int(years[-2]),
                    value=min(2020, int(years[-2]))
                )

                train_df = model_df[
                    model_df["year"] <= split_year
                ].copy()

                test_df = model_df[
                    model_df["year"] > split_year
                ].copy()

                c1, c2, c3 = st.columns(3)
                c1.metric("有效样本数", len(model_df))
                c2.metric("训练集样本数", len(train_df))
                c3.metric("测试集样本数", len(test_df))

                if len(test_df) == 0 or len(train_df) < 10:
                    st.warning("训练集或测试集样本不足，请调整年份。")

                else:
                    # 对省份进行独热编码
                    X_all = pd.get_dummies(
                        model_df[["province"] + feature_cols],
                        columns=["province"],
                        dtype=int
                    )

                    X_train = X_all.loc[train_df.index]
                    X_test = X_all.loc[test_df.index]
                    y_train = train_df[target_col]
                    y_test = test_df[target_col]

                    st.divider()
                    st.subheader("二、模型训练与精度比较")

                    if st.button("训练三个模型并开展验证", type="primary"):
                        from sklearn.ensemble import RandomForestRegressor
                        from sklearn.linear_model import LinearRegression
                        from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
                        from xgboost import XGBRegressor

                        models = {
                            "线性回归": LinearRegression(),

                            "随机森林": RandomForestRegressor(
                                n_estimators=300,
                                max_depth=5,
                                min_samples_leaf=2,
                                random_state=42,
                                n_jobs=-1
                            ),

                            "XGBoost": XGBRegressor(
                                n_estimators=200,
                                max_depth=2,
                                learning_rate=0.03,
                                subsample=0.9,
                                colsample_bytree=0.9,
                                reg_lambda=5,
                                objective="reg:squarederror",
                                random_state=42,
                                n_jobs=-1,
                                verbosity=0
                            )
                        }

                        results = {}
                        predictions = {}

                        with st.spinner("正在训练三个模型……"):
                            for name, model in models.items():
                                model.fit(X_train, y_train)
                                pred = model.predict(X_test)

                                predictions[name] = pred

                                results[name] = {
                                    "R²": r2_score(y_test, pred),
                                    "RMSE": mean_squared_error(
                                        y_test, pred
                                    ) ** 0.5,
                                    "MAE": mean_absolute_error(
                                        y_test, pred
                                    )
                                }

                        # 滚动时间窗口验证
                        rolling_results = []

                        with st.spinner("正在进行逐年滚动验证……"):
                            for test_year in years[6:]:
                                fold_train = model_df[
                                    model_df["year"] < test_year
                                ]
                                fold_test = model_df[
                                    model_df["year"] == test_year
                                ]

                                if len(fold_train) < 20 or fold_test.empty:
                                    continue

                                fold_X_train = X_all.loc[fold_train.index]
                                fold_X_test = X_all.loc[fold_test.index]

                                fold_y_train = fold_train[target_col]
                                fold_y_test = fold_test[target_col]

                                for name, model in models.items():
                                    fold_model = model.__class__(
                                        **model.get_params()
                                    )

                                    fold_model.fit(
                                        fold_X_train, fold_y_train
                                    )

                                    fold_pred = fold_model.predict(
                                        fold_X_test
                                    )

                                    rolling_results.append({
                                        "测试年份": int(test_year),
                                        "模型": name,
                                        "R²": r2_score(
                                            fold_y_test, fold_pred
                                        ),
                                        "RMSE": mean_squared_error(
                                            fold_y_test, fold_pred
                                        ) ** 0.5,
                                        "MAE": mean_absolute_error(
                                            fold_y_test, fold_pred
                                        )
                                    })

                        st.session_state.rolling_results = pd.DataFrame(
                            rolling_results
                        )

                        for key in ("scenario_details", "scenario_results", "scenario_parameters", "policy_grid", "shap_importance", "ai_report"):
                            st.session_state.pop(key, None)
                        st.session_state.ml_models = models
                        st.session_state.ml_predictions = predictions
                        st.session_state.ml_test = test_df.copy()
                        st.session_state.ml_features = X_train.columns.tolist()
                        st.session_state.ml_train_features = X_train.copy()
                        st.session_state.ml_test_features = X_test.copy()

                        st.session_state.ml_results = results
                        st.success("三个模型训练和滚动验证完成！")

                    # 展示训练结果
                    if "ml_results" in st.session_state:

                        results = st.session_state.ml_results
                        import plotly.express as px

                        st.subheader("三、测试集模型精度")

                        result_df = pd.DataFrame(results).T
                        result_df.index.name = "模型"

                        st.dataframe(
                            result_df.style.format("{:.4f}"),
                            use_container_width=True
                        )

                        best_model = min(
                            results,
                            key=lambda x: results[x]["RMSE"]
                        )

                        st.success(
                            f"当前测试集RMSE最低的模型：{best_model}"
                        )

                        st.caption(
                            "R²越高通常越好，RMSE和MAE越低通常越好。"
                            "模型优劣还需要结合滚动验证结果判断。"
                        )

                        st.divider()
                        st.subheader("四、滚动时间窗口验证")

                        rolling_df = st.session_state.get("rolling_results")

                        if rolling_df is None:
                            st.info("本次会话的滚动验证尚未完成。请重新点击「训练三个模型并开展验证」，并等待验证结束。")
                        elif rolling_df.empty:
                            st.info("当前数据没有满足条件的滚动验证年份。")
                        else:

                            st.write(
                                "每次使用测试年份之前的全部历史样本训练，"
                                "再预测该测试年份。"
                            )

                            st.dataframe(
                                rolling_df,
                                use_container_width=True,
                                hide_index=True
                            )

                            rolling_summary = (
                                rolling_df.groupby("模型", as_index=False)
                                [["RMSE", "MAE"]].mean()
                            )

                            st.markdown("**各模型滚动验证平均误差**")

                            st.dataframe(
                                rolling_summary,
                                use_container_width=True,
                                hide_index=True
                            )

                            fig_roll = px.line(
                                rolling_df,
                                x="测试年份",
                                y="RMSE",
                                color="模型",
                                markers=True,
                                title="不同预测年份的RMSE变化"
                            )

                            st.plotly_chart(
                                fig_roll,
                                use_container_width=True
                            )

                        st.divider()
                        st.subheader("五、真实值与预测值比较")

                        test_result = st.session_state.ml_test.copy()
                        test_result["真实碳排放量"] = (
                            test_result["emissions"]
                        )

                        for name, pred in st.session_state.ml_predictions.items():
                            test_result[name + "预测值"] = pred

                        st.dataframe(
                            test_result[
                                ["province", "year", "真实碳排放量"] +
                                [name + "预测值" for name in results]
                            ],
                            use_container_width=True,
                            hide_index=True
                        )

                        plot_data = test_result.melt(
                            id_vars=["province", "year"],
                            value_vars=["真实碳排放量"] +
                            [name + "预测值" for name in results],
                            var_name="数据类型",
                            value_name="碳排放量"
                        )

                        fig_pred = px.scatter(
                            plot_data,
                            x="year",
                            y="碳排放量",
                            color="数据类型",
                            hover_data=["province"],
                            title="真实碳排放量与模型预测值比较"
                        )

                        st.plotly_chart(
                            fig_pred,
                            use_container_width=True
                        )

                        st.divider()
                        st.subheader("六、SHAP模型可解释性分析")

                        st.write(
                            "SHAP用于解释模型如何利用各项特征形成预测结果。"
                            "本模块先以随机森林模型为例。"
                        )

                        
                        try:
                                import matplotlib.pyplot as plt
                                import numpy as np
                                import shap

                                plt.rcParams["font.sans-serif"] = [
                                    "Microsoft YaHei",
                                    "SimHei",
                                    "Arial Unicode MS",
                                    "Noto Sans CJK SC",
                                    "Noto Sans CJK JP",
                                ]
                                plt.rcParams["axes.unicode_minus"] = False
                                rf_model = st.session_state.ml_models["随机森林"]
                                explain_X = X_test.copy()

                                # 限制解释样本数量，减少计算时间
                                if len(explain_X) > 100:
                                    explain_X = explain_X.sample(100, random_state=42)

                                # 计算SHAP值
                                explainer = shap.TreeExplainer(rf_model)
                                shap_values = explainer.shap_values(explain_X)

                                # 兼容不同SHAP输出格式
                                if isinstance(shap_values, list):
                                    shap_array = np.asarray(shap_values[0])
                                else:
                                    shap_array = np.asarray(shap_values)

                                if shap_array.ndim == 3:
                                    shap_array = shap_array[:, :, 0]

                                # 检查SHAP值与特征数据是否匹配
                                if shap_array.shape != explain_X.shape:
                                    raise ValueError(
                                        f"SHAP值维度{shap_array.shape}与特征数据维度{explain_X.shape}不一致"
                                    )

                                # 中文特征名称映射
                                feature_names = {
                                    "population": "人口规模",
                                    "energy_consumption": "能源消费量",
                                    "secondary_share": "第二产业占比",
                                    "tertiary_share": "第三产业占比",
                                    "gdp": "地区生产总值",
                                    "urbanization": "城镇化率",
                                    "year": "年份"
                                }

                                # ==============================
                                # （1）全局特征影响排序
                                # ==============================

                                st.markdown("**（1）全局特征影响排序**")

                                importance = pd.DataFrame({
                                    "特征": explain_X.columns,
                                    "重要性": np.abs(shap_array).mean(axis=0)
                                })

                                # 合并省份虚拟变量
                                importance["展示类别"] = importance["特征"].apply(
                                    lambda x: "地区因素"
                                    if str(x).startswith("province_")
                                    else feature_names.get(str(x), str(x))
                                )

                                # 汇总各类特征的重要性
                                grouped_importance = (
                                    importance.groupby("展示类别")["重要性"]
                                    .sum()
                                    .sort_values(ascending=True)
                                )
                                st.session_state.shap_importance = (
    grouped_importance.sort_values(ascending=False)
)
                                # 保存SHAP全局特征重要性，供AI报告模块调用
                                st.session_state.shap_importance = (
                                    grouped_importance.sort_values(ascending=False)
                                )

                                # 绘制全局重要性图
                                fig1, ax1 = plt.subplots(figsize=(10, 6))

                                grouped_importance.plot(
                                    kind="barh",
                                    ax=ax1,
                                    color="#2878B5"
                                )

                                ax1.set_title("区域碳排放影响因素全局重要性")
                                ax1.set_xlabel("平均绝对SHAP值")
                                ax1.set_ylabel("影响因素")

                                plt.tight_layout()
                                st.pyplot(fig1, use_container_width=True)
                                plt.close(fig1)

                                # 展示具体重要性数值
                                st.markdown("**全局特征重要性数值表**")

                                importance_table = grouped_importance.sort_values(
                                    ascending=False
                                ).reset_index()

                                importance_table.columns = ["影响因素", "平均绝对SHAP值"]

                                st.dataframe(
                                    importance_table,
                                    use_container_width=True,
                                    hide_index=True
                                )

                                # ==============================
                                # （2）特征影响方向与分布
                                # ==============================

                                st.markdown("**（2）特征影响方向与分布**")

                                # 排除省份虚拟变量，只展示连续变量
                                continuous_cols = [
                                    col for col in explain_X.columns
                                    if not str(col).startswith("province_")
                                ]

                                if len(continuous_cols) > 0:

                                    # 获取连续变量对应的SHAP值
                                    continuous_indices = [
                                        explain_X.columns.get_loc(col)
                                        for col in continuous_cols
                                    ]

                                    continuous_shap = shap_array[:, continuous_indices]

                                    # 转换为中文特征名称
                                    explain_display = explain_X[continuous_cols].copy()

                                    explain_display.columns = [
                                        feature_names.get(str(col), str(col))
                                        for col in continuous_cols
                                    ]

                                    # 绘制SHAP蜂群图
                                    fig2 = plt.figure(figsize=(10, 7))

                                    shap.summary_plot(
                                        continuous_shap,
                                        explain_display,
                                        show=False,
                                        plot_type="dot",
                                        max_display=len(continuous_cols)
                                    )

                                    plt.tight_layout()
                                    st.pyplot(fig2, use_container_width=True)
                                    plt.close(fig2)

                                    st.caption(
                                        "说明：本图展示连续变量对模型预测结果的影响方向与分布。"
                                        "地区虚拟变量已在全局重要性图中合并展示。"
                                    )

                                else:
                                    st.warning("没有可用于绘制SHAP分布图的连续变量。")

                                # ==============================
                                # （3）结果解释
                                # ==============================

                                st.info(
                                    "SHAP值为正，表示该特征在对应样本中推动模型预测的碳排放量上升；"
                                    "SHAP值为负，表示推动模型预测的碳排放量下降。"
                                    "平均绝对SHAP值越大，说明该特征对模型预测结果的贡献越大。"
                                    "需要注意，SHAP反映的是模型预测贡献，不代表变量的因果效应。"
                                )

                        except Exception as e:
                                st.error(f"SHAP分析暂时无法完成：{e}")
                                st.info("请将错误信息截图发给我，我会根据实际环境调整。")
# =========================
# 8. 政策情景模拟
# =========================
elif page == "政策情景模拟":
    import pandas as pd
    import plotly.express as px

    st.header("政策情景模拟")
    st.write("调整能源消费与产业占比，比较不同政策情景下的预测结果。")
    models = st.session_state.get("ml_models")
    if not models:
        st.info("请先进入「减排潜力评估」，完成三个模型的训练。")
    else:
        features = st.session_state.ml_test_features
        observations = st.session_state.ml_test[["province", "year"]].reset_index(drop=True)
        years = observations["year"].sort_values().unique()
        st.caption(f"测试样本为 {years[0]}—{years[-1]} 年的 {len(observations)} 条省级年度记录。")
        previous = st.session_state.get("scenario_parameters", {})
        model_names = list(models)
        default_model = previous.get("使用模型", "随机森林")
        presets = {
            "自定义": None,
            "零调整校验": (0, 0),
            "课程默认参数": (10, 2),
            "较高调整幅度": (20, 5),
        }
        preset = st.selectbox("参数预设", list(presets))
        preset_values = presets[preset]
        st.caption("预设用于比较模型在不同参数下的响应。")
        with st.form("policy_inputs"):
            model_name = st.selectbox(
                "选择模拟所使用的模型", model_names,
                index=model_names.index(default_model) if default_model in model_names else 0,
            )
            if preset_values is None:
                c1, c2 = st.columns(2)
                energy_reduction = c1.slider(
                    "能源消费量下降幅度（%）", 0, 30,
                    value=previous.get("能源消费量下降幅度", 10), key="policy_energy",
                )
                industry_reduction = c2.slider(
                    "第二产业占比下降幅度（百分点）", 0, 10,
                    value=previous.get("第二产业占比下降幅度", 2), key="policy_industry",
                )
            else:
                energy_reduction, industry_reduction = preset_values
                st.write(f"本预设将能源消费量下调 **{energy_reduction}%**，"
                         f"第二产业占比下调 **{industry_reduction} 个百分点**。")
            compare_models = st.checkbox(
                "同时比较三个模型的模拟结果",
                value=previous.get("对比模型", False),
            )
            run_scenario = st.form_submit_button("开始模拟", type="primary")

        baseline_label = "基准情景"
        combined_label = "综合减排"
        scenario_names = [baseline_label, "能源效率提升", "产业结构优化", combined_label]

        def apply_policy(energy_drop, industry_drop):
            adjusted = features.copy()
            adjusted["energy_consumption"] *= 1 - energy_drop / 100
            original_share = features["secondary_share"]
            scale = 0.01 if original_share.max() <= 1 else 1
            adjusted["secondary_share"] = (original_share - industry_drop * scale).clip(lower=0)
            adjusted["tertiary_share"] += original_share - adjusted["secondary_share"]
            return adjusted

        if run_scenario:
            energy = apply_policy(energy_reduction, 0)
            industry = apply_policy(0, industry_reduction)
            combined = apply_policy(energy_reduction, industry_reduction)

            detail_frames = []
            with st.spinner("正在计算四种情景……"):
                for name in model_names if compare_models else [model_name]:
                    detail = observations.copy()
                    detail.columns = ["省份", "年份"]
                    detail["模型"] = name
                    for scenario, inputs in zip(scenario_names, [features, energy, industry, combined]):
                        detail[scenario] = models[name].predict(inputs)
                    detail_frames.append(detail)
            details = pd.concat(detail_frames, ignore_index=True)
            means = details.loc[details["模型"] == model_name, scenario_names].mean()
            reduction = means[baseline_label] - means
            rate = reduction / means[baseline_label] * 100 if means[baseline_label] != 0 else reduction * 0
            st.session_state.scenario_details = details
            st.session_state.scenario_results = pd.DataFrame({
                "政策情景": scenario_names,
                "平均预测碳排放量": means.to_numpy(),
                "相对基准情景减排量": reduction.to_numpy(),
                "减排率（%）": rate.to_numpy(),
            })
            st.session_state.scenario_parameters = {
                "能源消费量下降幅度": energy_reduction,
                "第二产业占比下降幅度": industry_reduction,
                "使用模型": model_name,
                "对比模型": compare_models,
            }
            st.session_state.pop("ai_report", None)
            st.success("政策情景模拟完成！")

        if "scenario_details" in st.session_state:
            parameters = st.session_state.scenario_parameters
            details = st.session_state.scenario_details
            st.subheader("模拟结果")
            st.caption(f"上次计算：{parameters['使用模型']}，能耗下调 {parameters['能源消费量下降幅度']}%，"
                       f"第二产业占比下调 {parameters['第二产业占比下降幅度']} 个百分点。"
                       "调整参数后点击开始模拟更新结果。")
            f1, f2 = st.columns(2)
            selected_years = f1.multiselect("筛选年份", sorted(details["年份"].unique()), placeholder="全部年份")
            provinces = f2.multiselect("筛选省份", sorted(details["省份"].unique()), placeholder="全部省份")
            filtered = details[
                details["年份"].isin(selected_years or details["年份"].unique())
                & details["省份"].isin(provinces or details["省份"].unique())
            ]
            if filtered.empty:
                st.warning("所选年份和省份没有共同的测试记录。")
            else:
                primary = filtered[filtered["模型"] == parameters["使用模型"]]
                totals = primary[scenario_names].sum()
                delta = totals[baseline_label] - totals[combined_label]
                pct = f"{delta / totals[baseline_label]:.2%}" if totals[baseline_label] != 0 else "—"
                a, b, c = st.columns(3)
                a.metric("基准预测总量（万吨）", f"{totals[baseline_label]:,.2f}")
                b.metric("综合情景减排量（万吨）", f"{delta:,.2f}")
                c.metric("综合情景减排率", pct)
                overview, regional, records = st.tabs(["情景与模型对比", "省际差异", "逐年逐省明细"])
                with overview:
                    by_model = filtered.groupby("模型", sort=False)[scenario_names].sum()
                    comparison = by_model.reset_index().melt(
                        id_vars="模型", var_name="政策情景", value_name="预测排放总量（万吨）"
                    )
                    comparison["减排量（万吨）"] = comparison["模型"].map(by_model[baseline_label]) - comparison["预测排放总量（万吨）"]
                    bases = comparison["模型"].map(by_model[baseline_label])
                    comparison["减排率（%）"] = 100 * comparison["减排量（万吨）"] / bases.where(bases != 0)
                    st.plotly_chart(px.bar(comparison, x="政策情景", y="减排量（万吨）", color="模型",
                                           barmode="group"), width="stretch")
                    st.dataframe(comparison.round(4), hide_index=True, width="stretch")
                    st.download_button("下载情景对比 CSV", comparison.to_csv(index=False).encode("utf-8-sig"),
                                       file_name="情景与模型对比.csv", mime="text/csv", on_click="ignore")
                with regional:
                    scenario = st.selectbox("选择省际分析情景", scenario_names[1:], index=2)
                    regions = primary.groupby("省份")[[baseline_label, scenario]].sum()
                    regions["减排量（万吨）"] = regions[baseline_label] - regions[scenario]
                    regions = regions.sort_values("减排量（万吨）", ascending=False).reset_index()
                    st.plotly_chart(px.bar(regions, x="省份", y="减排量（万吨）"), width="stretch")
                    st.dataframe(regions.round(4), hide_index=True, width="stretch")
                with records:
                    st.dataframe(filtered.round(4), hide_index=True, width="stretch")
                    st.download_button("下载筛选明细 CSV", filtered.to_csv(index=False).encode("utf-8-sig"),
                                       file_name="逐年逐省情景明细.csv", mime="text/csv", on_click="ignore")
                st.caption("图表合计所选省份和年份的测试记录。负减排量表示预测排放增加。"
                           "结果反映给定模型和参数下的条件模拟。")

        st.divider()
        st.subheader("政策参数压力测试")
        st.caption("在完整测试样本上比较 42 组政策参数。调整目标后即可重新判定达标，无需重新预测。")
        energy_col = "能耗降幅（%）"
        industry_col = "第二产业占比降幅（百分点）"
        energy_steps = list(range(0, 31, 5))
        industry_steps = list(range(0, 11, 2))

        if st.button("运行 42 组参数的三模型压力测试"):
            combinations = [(e, i) for e in energy_steps for i in industry_steps]
            with st.spinner("正在批量计算各模型的情景预测……"):
                batch = pd.concat([apply_policy(e, i) for e, i in combinations], ignore_index=True)
                grid = pd.DataFrame(combinations, columns=[energy_col, industry_col])
                for name, fitted_model in models.items():
                    baseline = fitted_model.predict(features).sum()
                    prediction = fitted_model.predict(batch).reshape(len(combinations), len(features)).sum(axis=1)
                    rates = (baseline - prediction) / baseline * 100 if baseline > 0 else float("nan")
                    grid[name] = rates
                    if baseline > 0:
                        grid.loc[(grid[energy_col] == 0) & (grid[industry_col] == 0), name] = 0.0
            st.session_state.policy_grid = grid

        if "policy_grid" in st.session_state:
            grid = st.session_state.policy_grid.copy()
            target = st.slider("减排率目标（%）", 0.0, 30.0, value=4.0, step=0.5)
            grid["模型最低预测减排率（%）"] = grid[model_names].min(axis=1, skipna=False)
            grid["模型最高预测减排率（%）"] = grid[model_names].max(axis=1, skipna=False)
            grid["达标模型数"] = (grid[model_names] >= target).sum(axis=1)
            valid = grid[model_names].notna().all(axis=1)
            if not valid.all():
                st.warning("存在基准预测总量非正的模型，相关减排率无法定义。")
            qualifies = valid & (grid["达标模型数"] == len(model_names))
            a, b, c = st.columns(3)
            a.metric("全部模型达标", int(qualifies.sum()))
            b.metric("部分模型达标", int((valid & grid["达标模型数"].between(1, len(model_names) - 1)).sum()))
            c.metric("无模型达标", int((valid & (grid["达标模型数"] == 0)).sum()))

            chart_view = st.selectbox("热力图显示", ["达标模型数", "模型最低预测减排率（%）", *model_names])
            values = grid.pivot(index=industry_col, columns=energy_col, values=chart_view)
            chart_labels = {"x": energy_col, "y": industry_col,
                            "color": chart_view if chart_view not in model_names else "预测减排率（%）"}
            plot = px.imshow(values.to_numpy(), x=energy_steps, y=industry_steps, origin="lower",
                             labels=chart_labels, text_auto=".0f" if chart_view == "达标模型数" else ".1f",
                             aspect="auto", color_continuous_scale="Teal")
            if chart_view == "达标模型数":
                plot.update_coloraxes(cmin=0, cmax=len(model_names), colorbar_dtick=1)
            plot.update_xaxes(tickmode="array", tickvals=energy_steps)
            plot.update_yaxes(tickmode="array", tickvals=industry_steps)
            st.plotly_chart(plot, width="stretch")

            st.markdown("**复核一个参数组合**")
            a, b = st.columns(2)
            chosen_energy = a.selectbox("复核能耗降幅（%）", energy_steps, index=2)
            chosen_industry = b.selectbox("复核第二产业占比降幅（百分点）", industry_steps, index=1)
            cell = grid.loc[(grid[energy_col] == chosen_energy) & (grid[industry_col] == chosen_industry)].iloc[0]
            check = pd.DataFrame({"模型": model_names,
                                  "预测减排率（%）": [cell[name] for name in model_names]})
            check["达到目标"] = check["预测减排率（%）"].map(
                lambda rate: "无法计算" if pd.isna(rate) else ("达到" if rate >= target else "未达到")
            )
            st.dataframe(check.round(3), hide_index=True, width="stretch")

            with st.expander("查看全部模型达标的参数组合"):
                choices = grid.loc[qualifies, [energy_col, industry_col, *model_names,
                                              "模型最低预测减排率（%）"]]
                if choices.empty:
                    st.info("当前目标下，网格内没有全部模型达标的组合。")
                else:
                    st.dataframe(choices.round(3), hide_index=True, width="stretch")
            grid["减排率目标（%）"] = target
            st.download_button("下载压力测试 CSV", grid.to_csv(index=False).encode("utf-8-sig"),
                               file_name="政策参数压力测试.csv", mime="text/csv", on_click="ignore")
            st.caption("达标依据是各模型在同一组测试样本上的预测减排率。模型间一致性用于检查结论对模型选择的敏感性。")
# =========================
# 9. AI智能报告
# =========================

elif page == "AI智能报告":
    import json

    import numpy as np
    import pandas as pd

    st.header("AI智能分析报告")

    st.markdown(
        "本模块基于机器学习模型、SHAP可解释性分析"
        "和政策情景模拟结果，调用DeepSeek大语言模型，"
        "自动生成区域碳排放分析报告。"
    )

    st.divider()

    # ==================================
    # 一、检查现有分析结果
    # ==================================

    ml_results = st.session_state.get("ml_results", None)

    shap_importance = st.session_state.get(
        "shap_importance", None
    )

    scenario_results = st.session_state.get(
        "scenario_results", None
    )

    scenario_parameters = st.session_state.get(
        "scenario_parameters", None
    )

    ml_models = st.session_state.get("ml_models", None)

    st.subheader("一、数据与分析结果检查")

    col1, col2, col3 = st.columns(3)

    with col1:
        if ml_results:
            st.success("机器学习模型结果已获取")
        else:
            st.warning("尚未获取模型评价结果")

    with col2:
        if shap_importance is not None:
            st.success("SHAP分析结果已获取")
        else:
            st.warning("尚未获取SHAP分析结果")

    with col3:
        if scenario_results is not None:
            st.success("政策模拟结果已获取")
        else:
            st.warning("尚未获取政策模拟结果")

    # ==================================
    # 二、数据整理函数
    # ==================================

    def make_json_safe(obj):

        if isinstance(obj, pd.DataFrame):
            return obj.to_dict(orient="records")

        elif isinstance(obj, pd.Series):
            return obj.to_dict()

        elif isinstance(obj, np.ndarray):
            return obj.tolist()

        elif isinstance(obj, np.generic):
            return obj.item()

        elif isinstance(obj, dict):
            return {
                str(k): make_json_safe(v)
                for k, v in obj.items()
            }

        elif isinstance(obj, (list, tuple)):
            return [make_json_safe(v) for v in obj]

        elif isinstance(obj, float) and not np.isfinite(obj):
            return None

        else:
            return obj

    # ==================================
    # 三、构建分析数据
    # ==================================

    analysis_data = {
        "模型评价结果": make_json_safe(ml_results),
        "SHAP全局特征重要性": make_json_safe(
            shap_importance
        ),
        "政策情景模拟结果": make_json_safe(
            scenario_results
        ),
        "政策参数": make_json_safe(
            scenario_parameters
        ),
        "已训练模型名称": (
            list(ml_models.keys())
            if isinstance(ml_models, dict)
            else []
        )
    }

    with st.expander("查看传递给DeepSeek的分析数据"):
        st.json(analysis_data)

    # ==================================
    # 四、生成AI分析报告
    # ==================================

    st.subheader("二、AI智能报告生成")

    if st.button(
        "生成区域碳排放分析报告",
        type="primary",
        use_container_width=True
    ):

        if not ml_results:
            st.error("请先完成机器学习模型训练。")

        elif shap_importance is None:
            st.error("请先完成SHAP可解释性分析。")

        elif scenario_results is None:
            st.error("请先完成政策情景模拟。")

        else:

            try:

                # 连接DeepSeek API
                from openai import OpenAI

                client = OpenAI(
                    api_key=st.secrets["DEEPSEEK_API_KEY"],
                    base_url="https://api.deepseek.com"
                )

                # 构建系统提示词
                system_prompt = """
                你是一名区域经济学、环境经济学和碳排放
                领域的研究专家，同时具有机器学习模型
                分析和政策评估经验。

                你的任务是根据系统提供的真实计算结果，
                撰写一份严谨、完整、规范的中文学术分析报告。

                报告必须包含以下七个部分：

                一、研究背景与模型概况
                二、机器学习模型预测性能分析
                三、SHAP全局特征重要性分析
                四、区域碳排放主要影响因素分析
                五、政策情景模拟结果分析
                六、区域碳减排政策建议
                七、研究局限性与未来展望

                写作要求：

                1. 严格依据输入数据，不得编造数值。
                2. 对模型R²、RMSE、MAE进行客观解释。
                3. 根据SHAP重要性结果分析主要影响因素。
                4. SHAP重要性代表模型特征贡献，
                   不得将其直接解释为因果效应。
                5. 如果只有SHAP全局重要性数据，
                   不得擅自推断变量的正负影响方向。
                6. 结合政策模拟的实际数值分析减排效果。
                7. 如果缺少某项数据，应明确指出数据不足，
                   不得自行补充。
                8. 政策建议应与模型结果相联系。
                9. 使用规范的中文学术论文表达。
                10. 适当使用标题、段落和条目，使报告
                    结构清晰，具有研究报告的完整性。
                """

                user_prompt = f"""
                请根据以下区域碳排放分析系统的实际计算结果，
                生成一份完整的区域碳排放分析报告。

                以下是系统传递的数据：

                {json.dumps(
                    analysis_data,
                    ensure_ascii=False,
                    indent=2
                )}

                请特别注意：
                - 不要虚构研究区域和样本年份。
                - 不要虚构模型预测精度。
                - 不要虚构SHAP特征重要性。
                - 不要虚构政策减排量和减排率。
                - 数据不充分的地方应明确说明。

                请直接输出完整的中文分析报告。
                """

                with st.spinner(
                    "DeepSeek正在分析模型结果并生成报告，请稍候……"
                ):

                    response = client.chat.completions.create(
                        model="deepseek-flash",
                        messages=[
                            {
                                "role": "system",
                                "content": system_prompt
                            },
                            {
                                "role": "user",
                                "content": user_prompt
                            }
                        ],
                        stream=False,
                        temperature=0.3,
                        max_tokens=10000
                    )

                    report = response.choices[0].message.content

                if not report or not report.strip():
                    raise ValueError("DeepSeek返回的报告内容为空。")

                # 保存生成的报告
                st.session_state.ai_report = report

                st.success("AI分析报告生成成功！")
            except Exception as e:

                st.error("AI智能报告生成失败")

                st.write("错误类型：", type(e).__name__)

                st.exception(e)

    # ==================================
    # 五、报告展示与下载
    # ==================================

    if "ai_report" in st.session_state:

        st.divider()

        st.subheader("三、区域碳排放智能分析报告")

        st.markdown(
            st.session_state.ai_report
        )

        st.download_button(
            label="下载AI分析报告",
            data=st.session_state.ai_report,
            file_name="区域碳排放智能分析报告.md",
            mime="text/markdown",
            use_container_width=True
        )

        st.success("报告已生成，可以在线查看或下载。")
# =========================
# 10. 页脚
# =========================
st.divider()
st.caption(
    "东部地区碳减排智能决策平台 | "
    "AI-based Regional Carbon Emission Reduction Assessment System"
)
