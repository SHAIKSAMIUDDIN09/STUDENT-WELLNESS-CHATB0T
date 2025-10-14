import streamlit as st
from huggingface_hub import InferenceClient

# -------------------------------
# Hugging Face token safely
# -------------------------------
try:
    HF_TOKEN = st.secrets["HF_TOKEN"]  # Cloud secret
except KeyError:
    st.error("HF_TOKEN not found! Please add your Hugging Face token in Streamlit Cloud Secrets.")
    st.stop()  # Stop app if token is missing

# -------------------------------
# Streamlit page setup
# -------------------------------
st.set_page_config(page_title="Student Wellness Chatbot", layout="wide")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "mood" not in st.session_state:
    st.session_state.mood = "😊 Normal"

# -------------------------------
# Sidebar - Mood Tracker
# -------------------------------
st.sidebar.header("🧠 Mood Tracker")
moods = ["😊 Normal", "😢 Sad", "😡 Angry", "😌 Calm", "😔 Upset", "😎 Cool"]
selected_mood = st.sidebar.radio("How are you feeling today?", moods)
st.session_state.mood = selected_mood
st.sidebar.write(f"**Selected mood:** {selected_mood}")

st.sidebar.markdown("---")
st.sidebar.header("⚙️ Settings & Mood")
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7, 0.05)
max_tokens = st.sidebar.slider("Max new tokens", 50, 1024, 300)
max_messages = st.sidebar.number_input("Max chat messages to keep", 10, 100, 40)

# -------------------------------
# Main Chat Interface
# -------------------------------
st.title("🌱 Student Wellness Chatbot")
st.caption("Type how you're feeling. I'm here to support you with empathy and encouragement 💬")

user_input = st.text_input("🔥 What's on your mind?", placeholder="e.g., 'I feel anxious about exams'")

if st.button("Send") and user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    with st.spinner("Thinking..."):
        # -------------------------------
        # Option 1: Mock response (Cloud-safe, default)
        # -------------------------------
        response = f"I hear you are feeling {selected_mood}. Remember to stay positive! 🌟"

        # -------------------------------
        # Option 2: Real Hugging Face API call
        # Uncomment below lines when HF_TOKEN and model access is ready
        # -------------------------------
        # client = InferenceClient("meta-llama/Meta-Llama-3-8B", token=HF_TOKEN)
        # response = client.text_generation(
        #     f"You are a kind and empathetic student wellness assistant. "
        #     f"The student currently feels {selected_mood}. Respond supportively to this message: {user_input}",
        #     temperature=temperature,
        #     max_new_tokens=max_tokens,
        # )

    st.session_state.chat_history.append({"role": "assistant", "content": response})

# -------------------------------
# Chat History Display
# -------------------------------
st.markdown("### 💬 Chat History")
for chat in st.session_state.chat_history[-max_messages:]:
    if chat["role"] == "user":
        st.markdown(f"**🧍‍♂️ You:** {chat['content']}")
    else:
        st.markdown(f"**🤖 Chatbot:** {chat['content']}")

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit & Hugging Face (mock response for Cloud testing)")
