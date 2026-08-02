import streamlit as st
import pandas as pd
import random
import time

# -----------------------------
# 页面设置
# -----------------------------
st.set_page_config(
    page_title="鹿禾RISE歌单",
    page_icon="🎵",
    layout="wide"
)

# -----------------------------
# 读取歌曲库
# -----------------------------
df = pd.read_excel("歌单.xlsx")

# 防止空值
df = df.fillna("")

# -----------------------------
# 分类映射（包含匹配）
# -----------------------------
CATEGORY_MAP = {
    "🎵 流行": "流行",
    "🏮 国风": "国风|古风|中国风",
    "🎸 民谣": "民谣",
    "🎷 R&B": "R&B",
    "🤘 摇滚": "摇滚"
}

# -----------------------------
# 标题
# -----------------------------
st.markdown(
    "<h1 style='text-align:center;'>🎵 鹿禾RISE歌单</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align:center;'>歌单搜索 / 盲盒点歌</h3>",
    unsafe_allow_html=True
)

st.divider()

# -----------------------------
# 六个按钮
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    pop = st.button("🎵 流行", use_container_width=True)

with col2:
    china = st.button("🏮 国风", use_container_width=True)

with col3:
    folk = st.button("🎸 民谣", use_container_width=True)

col4, col5, col6 = st.columns(3)

with col4:
    rnb = st.button("🎷 R&B", use_container_width=True)

with col5:
    rock = st.button("🤘 摇滚", use_container_width=True)

with col6:
    blind = st.button("🎲 盲盒点歌", use_container_width=True)

st.divider()

# -----------------------------
# 搜索
# -----------------------------
keyword = st.text_input(
    "🔍 搜索（歌名 / 歌手 / 类型 / 编号）"
)

if keyword:

    result = df[
        df.astype(str)
        .apply(
            lambda row:
            row.str.contains(
                keyword,
                case=False,
                na=False
            )
        )
        .any(axis=1)
    ]

    st.subheader("搜索结果")

    st.dataframe(
        result,
        use_container_width=True
    )

# -----------------------------
# 分类按钮
# -----------------------------
def show_category(regex, title):

    result = df[
        df["类型"].astype(str).str.contains(
            regex,
            regex=True,
            na=False
        )
    ]

    st.subheader(title)

    st.dataframe(
        result,
        use_container_width=True
    )


if pop:
    show_category(CATEGORY_MAP["🎵 流行"], "🎵 流行歌曲")

if china:
    show_category(CATEGORY_MAP["🏮 国风"], "🏮 国风歌曲")

if folk:
    show_category(CATEGORY_MAP["🎸 民谣"], "🎸 民谣歌曲")

if rnb:
    show_category(CATEGORY_MAP["🎷 R&B"], "🎷 R&B歌曲")

if rock:
    show_category(CATEGORY_MAP["🤘 摇滚"], "🤘 摇滚歌曲")

# -----------------------------
# 盲盒
# -----------------------------
if blind:

    st.subheader("🎁 今日盲盒")

    box = st.empty()

    # 数字滚动动画
    for _ in range(25):

        n = random.randint(
            int(df["盲盒编号"].min()),
            int(df["盲盒编号"].max())
        )

        box.markdown(
            f"<h1 style='text-align:center;'>🎲 {n:03d}</h1>",
            unsafe_allow_html=True
        )

        time.sleep(0.08)

    # 最终歌曲
    song = df.sample(1).iloc[0]

    box.markdown(
        f"""
        <h1 style='text-align:center;'>🎉 抽中了！</h1>
        """,
        unsafe_allow_html=True
    )

    st.success(f"编号：{int(song['盲盒编号']):03d}")

    st.markdown(f"### 🎵 {song['歌名']}")
    st.markdown(f"**👤 歌手：** {song['歌手']}")
    st.markdown(f"**🏷 类型：** {song['类型']}")

st.divider()

st.caption("© 鹿禾 Music Library")
