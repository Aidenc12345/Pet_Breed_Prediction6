import streamlit as st
from fastai.vision.all import *

st.title(":orange[Cat or Dog Classifier]")
st.text("Hello this is Aiden")

def is_cat(f):
    return f[0].isupper()

cat_vs_dog_model = load_learner("cat_vs_dog_model.pkl")

uploaded_file = st.file_uploader("Upload your file here", type=["csv", "txt", "png", "jpg"])
if uploaded_file is not None:
    fastai_img = PILImage.create(uploaded_file)
    prediction = cat_vs_dog_model.predict(fastai_img)

    img_label = None
    confidence_level = prediction[2][1]
    if prediction[0] == 'True':
        if confidence_level >= 0.90:
            img_label = f"I am very confident that this is a CAT- {confidence_level:.2%} "
        else:
            img_label = f"I THINK that this is a CAT  - {confidence_level:.2%}"
    else:
        confidence_level = prediction[2][0]
        if confidence_level >= 0.90:
            img_label = f"I am very confident that this is a DOG - {confidence_level:.2%} "
        else:
            img_label = f"I THINK that this is a DOG  - {confidence_level:.2%}"




    st.text(img_label)
    st.image(uploaded_file, caption = "Uploaded Image", use_container_width=True)

#pip install -r requirements.txt

#streamlit run dog_cat_prediction.py


#A PyTorch tensor of probabilities,
# where each value corresponds to
# the likelihood that the image
# belongs to a specific class.







