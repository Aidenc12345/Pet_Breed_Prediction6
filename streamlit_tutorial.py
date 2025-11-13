import streamlit as st


st.title(":orange[Cat or Dog Classifier]")

st.text("Hello this is Aiden")

uploaded_file = st.file_uploader("Upload your file here", type=["csv", "txt", "png", "jpg"])
if uploaded_file is not None:
    st.image(uploaded_file, caption = "Uploaded Image", use_container_width=True)

#pip install -r requirements.txt

#streamlit run streamlit_tutorial.py



if st.button("Url"):
      st.text(uploaded_file)
      st.text("")

st.text_input("notes")




