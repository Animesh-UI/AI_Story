import streamlit as st
from PIL import Image

from modules.caption_model import generate_caption
from modules.story_generator import generate_story

st.set_page_config(
    page_title="AI Image Story Generator",
    page_icon="📖"
)

st.title("📖 AI Image → Story Generator")

st.write(
    "Upload an image and generate a full AI story from it."
)

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Generate Story"):

        # Caption Generation
        with st.spinner("Generating caption..."):
            caption = generate_caption(image)

        st.subheader("📝 Image Caption")
        st.write(caption)

        # Story Generation
        with st.spinner("Generating story..."):
            story = generate_story(caption)

        st.subheader("📚 Generated Story")
        st.write(story)
