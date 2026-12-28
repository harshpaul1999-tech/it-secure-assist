from pathlib import Path

import streamlit as st

from it_secure_assist.retrieval import KnowledgeBase

st.set_page_config(page_title="IT Secure Assist", page_icon="🔐", layout="centered")
st.title("🔐 IT Secure Assist")
st.caption("Technology & IT industry capstone · Source-grounded cybersecurity learning assistant")
st.info("Educational guidance only. Do not enter credentials, personal data, or confidential incident details. For a live incident, contact your organization’s security team.")

@st.cache_resource
def load_kb():
    return KnowledgeBase(Path(__file__).parent / "data" / "knowledge.jsonl")

kb = load_kb()
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            st.caption("Sources: " + " · ".join(f"[{s['title']}]({s['url']})" for s in message["sources"]))

if prompt := st.chat_input("Ask an IT security question…"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    result = kb.answer(prompt)
    with st.chat_message("assistant"):
        st.markdown(result["answer"])
        st.caption(f"Top retrieval similarity: {result['confidence']:.3f} · " + ("Evidence not found; response abstained" if result["abstained"] else "Review linked sources"))
        if result["sources"]:
            st.caption("Sources: " + " · ".join(f"[{s['title']}]({s['url']})" for s in result["sources"]))
    st.session_state.messages.append({"role": "assistant", "content": result["answer"], "sources": result["sources"]})

with st.sidebar:
    st.subheader("About this demo")
    st.write(f"Knowledge entries: **{len(kb.items)}**")
    st.write("The baseline retrieves curated source-backed answers. Optional LoRA training is documented in the repository; the demo does not claim that an adapter has already been trained.")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
