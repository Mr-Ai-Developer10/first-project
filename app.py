import random
import streamlit as st
from ollama import Options, RequestError, ResponseError, generate, list as ollama_list

st.set_page_config(page_title="Local Ollama Streamlit App", layout="centered")

@st.cache_resource
def get_available_models():
    try:
        response = ollama_list()
        return [model.model for model in response.models]
    except Exception as error:
        return error

st.title("Streamlit Ollama Local Model Demo")
st.markdown(
    "This app uses a local Ollama model for text generation. "
    "Make sure Ollama is installed and a model is available locally."
)

model_source = get_available_models()

if isinstance(model_source, Exception):
    st.error(f"Unable to list Ollama models: {model_source}")
    st.caption("Verify that Ollama is installed and running, and that the local model daemon is reachable.")
    st.stop()

if not model_source:
    st.warning("No Ollama models found locally. Pull a model with `ollama pull <model>`.")
    st.stop()

model_name = st.selectbox("Choose a local Ollama model", model_source)
prompt = st.text_area("Enter a prompt", value="Once upon a time")
max_tokens = st.slider("Maximum tokens", min_value=16, max_value=256, value=64, step=16)
temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.8, step=0.05)
top_p = st.slider("Top-p", min_value=0.0, max_value=1.0, value=0.95, step=0.05)
num_samples = st.slider("Number of outputs", min_value=1, max_value=3, value=1)

if st.button("Generate"):
    if not prompt.strip():
        st.warning("Please enter a prompt before generating.")
    else:
        with st.spinner("Generating text with Ollama..."):
            outputs = []
            for _ in range(num_samples):
                options = Options(
                    num_predict=max_tokens,
                    temperature=temperature,
                    top_p=top_p,
                    seed=random.randint(1, 2**31 - 1),
                )
                try:
                    response = generate(model=model_name, prompt=prompt, options=options)
                except (RequestError, ResponseError, Exception) as error:
                    st.error(f"Text generation failed: {error}")
                    outputs = []
                    break
                outputs.append(response.response or "")

        for idx, text in enumerate(outputs, start=1):
            st.subheader(f"Output {idx}")
            st.write(text)
