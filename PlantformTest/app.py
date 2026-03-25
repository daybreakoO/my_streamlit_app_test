# 这是一个极简的 Streamlit 测试页面，专门用于部署验证
import streamlit as st

# 页面标题
st.title("✅ Streamlit 部署测试成功")

# 展示文字
st.subheader("这是一个用于软著申请的测试页面")
st.write("如果你能看到这个界面，说明你的项目已经成功部署到公网！")

# 展示一个小功能
st.success("🎉 部署成功！可以正常访问")

# 底部信息
st.markdown("---")
st.caption("软著测试专用 - 公网可访问")