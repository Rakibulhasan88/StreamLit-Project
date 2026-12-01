import streamlit as st

st.title("Input your file",anchor=False)
st.divider()

images = st.file_uploader("Upload your file",
                 type=["jpg","png","jpeg","pdf"],
                 accept_multiple_files=True)


if images:
    col = st.columns(len(images))
    
    for i, per_image in enumerate (images):
        with col[i]:
            st.image(per_image)
        