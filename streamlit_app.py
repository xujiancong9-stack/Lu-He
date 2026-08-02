import streamlit as st
import pandas as pd


# 读取歌曲库
df = pd.read_excel("歌单.xlsx")


st.title("🎵 歌曲查询系统")


keyword = st.text_input(
    "请输入歌名、歌手、类型或盲盒编号"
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


    st.dataframe(
        result,
        use_container_width=True
    )

else:

    st.info("请输入关键词开始搜索")