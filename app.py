
import streamlit as st
import requests

st.set_page_config(
    page_title="Property QC Assistant",
    page_icon="🏢",
    layout="centered"
)

st.title("🏢 Property QC Assistant")
st.write("Upload a property image for Qwen AI analysis.")

# Backend URL from Streamlit Cloud Secrets
api_url = st.secrets.get("API_URL", "")

# Allow manual URL entry during local testing
if not api_url:
    api_url = st.text_input(
        "Colab API URL",
        placeholder="Enter your FastAPI backend URL"
    )

uploaded_file = st.file_uploader(
    "Upload Property Image",
    type=["jpg", "jpeg", "png"]
)


def analyze_with_qwen(image_file, api_url):

    response = requests.post(
        f"{api_url.rstrip('/')}/analyze",
        files={
            "file": (
                image_file.name,
                image_file.getvalue(),
                image_file.type or "image/jpeg"
            )
        },
        headers={
            "ngrok-skip-browser-warning": "true"
        },
        timeout=900
    )

    response.raise_for_status()
    return response.json()


if uploaded_file is not None:

    st.image(
        uploaded_file,
        caption="Uploaded Property",
        use_container_width=True
    )

    if st.button("Analyze Property", type="primary"):

        if not api_url.strip():
            st.error("Backend API URL is missing.")

        else:
            try:
                with st.spinner("Analyzing with Qwen AI..."):

                    result = analyze_with_qwen(
                        uploaded_file,
                        api_url
                    )

                st.subheader("Qwen Analysis")
                st.json(result)

            except requests.exceptions.Timeout:
                st.error("Backend timed out. Please try again.")

            except requests.exceptions.RequestException as e:
                st.error(f"API connection failed: {e}")

            except Exception as e:
                st.error(f"Analysis failed: {e}")
