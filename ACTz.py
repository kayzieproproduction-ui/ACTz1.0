import streamlit as st
import pandas as pd
import random
from datetime import datetime

# --- 1. APP CONFIGURATION ---
st.set_page_config(
    page_title="ACTz",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional Cinema UI Styling
st.markdown("""
    <style>
    .main { background-color: #0d1117; color: #c9d1d9; }
    .stTextArea textarea { font-size: 16px !important; border-radius: 12px; background-color: #161b22; color: white; border: 1px solid #30363d; }
    .stButton>button { border-radius: 8px; font-weight: 600; width: 100%; transition: 0.3s; }
    .clip-card { background-color: #21262d; padding: 15px; border-radius: 12px; border: 1px solid #30363d; margin-bottom: 10px; }
    .pinned-header { color: #f1e05a; font-weight: bold; border-bottom: 1px solid #30363d; padding-bottom: 5px; margin-bottom: 10px; }
    @media (max-width: 600px) { 
        h1 { font-size: 20px !important; } 
        .stTabs [data-baseweb="tab"] { font-size: 10px; padding: 4px; } 
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. DATA CONSTANTS ---
actor_db = {
    "👦 Boys (10 Types)": [f"B{i}-Junior" for i in range(1, 11)],
    "👧 Girls (10 Types)": [f"G{i}-Junior" for i in range(1, 11)],
    "👨 Adult Men (10 Types)": [f"M{i}-Pro" for i in range(1, 11)],
    "👩 Adult Women (10 Types)": [f"W{i}-Pro" for i in range(1, 11)],
    "👴 Old Men (10 Types)": [f"OM{i}-Senior" for i in range(1, 11)],
    "👵 Old Women (10 Types)": [f"OW{i}-Senior" for i in range(1, 11)],
    "🤖 Non-Human/AI (10 Types)": [f"R{i}-Spec" for i in range(1, 11)],
    "🐾 Animals/Creatures": ["Animal Roster (Multi-Mix)"]
}

vibe_groups = {
    "Cinematic/Lead": ["Heroic", "Cinematic", "Brave", "Defeated", "Command", "In Awe"],
    "Youthful/Emotional": ["Playful", "Innocent", "Giggling", "Crying", "Curious", "Shy", "Laughing", "Nervous"],
    "Senior/Gravel": ["Old", "Wise", "Raspy", "Sick", "Comforting", "Frail", "Stern", "Near Death"],
    "Tech/AI": ["Precision", "Intellectual", "Glitch", "Annoying", "Friendly AI", "Rogue Bot", "Static"],
    "Abstract/Dark": ["Growling", "Whispering", "Ghostly", "Eternal", "Beastly", "Evil", "Mocking"],
    "Social/Silly": ["Singingful", "Jumpy", "Silly", "Goofy", "Cheeky", "Snarky", "Stubborn", "Gibberish"],
    "Professional/Pro": ["Anchor", "Training", "Sales", "News", "Polished", "Fast", "Mannered", "Bossy", "Arrogant"],
    "Animal Sounds": ["Rooster", "Chicken", "Dog", "Cat", "Cow", "Sheep", "Goat", "Lamb", "Bee", "Lion", "Tiger", "Seal", "Whale", "Spider", "Pig", "Rat", "Donkey", "Horse", "Bear", "Rhino", "Eagle", "Fish", "Puppy", "Kitten", "Chick", "Swan"]
}

languages = ["🇺🇸 English", "🇲🇾 Malay", "🇨🇳 Mandarin", "🇫🇷 French", "🇪🇸 Spanish"]

# --- 3. SESSION STATE ---
if 'clips' not in st.session_state: st.session_state.clips = []
if 'pinned' not in st.session_state: st.session_state.pinned = []
if 'script_content' not in st.session_state: st.session_state.script_content = ""
if 'voice_seed' not in st.session_state: st.session_state.voice_seed = 42

api_key = st.secrets.get("VOICE_API_KEY", "")

# --- 4. APP LOGIC ---
def main():
    st.title("🎙️ ACTz")
    st.caption("build by KayziePro Studio")
    st.info("👋 Welcome, **Director**.")

    with st.sidebar:
        st.header("👤 Talent Roster")
        
        if st.session_state.pinned:
            st.markdown('<div class="pinned-header">📌 Pinned Favorites</div>', unsafe_allow_html=True)
            for p in st.session_state.pinned:
                p1, p2 = st.columns([4, 1])
                p1.caption(f"⭐ {p}")
                if p2.button("X", key=f"un_{p}"):
                    st.session_state.pinned.remove(p); st.rerun()
            st.divider()

        category = st.selectbox("Group Category", list(actor_db.keys()))
        actor = st.selectbox("Actor ID", actor_db[category])
        if st.button("📌 Pin Actor"):
            if actor not in st.session_state.pinned: st.session_state.pinned.append(actor); st.rerun()

        st.divider()
        st.subheader("🗣️ Style Engine")
        lang = st.selectbox("Language", languages)
        vibe_cat = st.selectbox("Vibe Category", list(vibe_groups.keys()))
        selected_vibe = st.selectbox("Expression", vibe_groups[vibe_cat])

    tab_prod, tab_edit, tab_guide = st.tabs(["🏗️ Production", "🛠️ Clip Manager", "📖 Director's Guide"])

    with tab_prod:
        col_m, col_t = st.columns([2, 1])
        with col_m:
            st.subheader("🖋️ Script Area")
            st.session_state.script_content = st.text_area("Input script (Phonetic spelling recommended):", 
                                                         value=st.session_state.script_content, 
                                                         height=300, key="main_script")
            
            c1, c2 = st.columns(2)
            with c1:
                if st.button("▶️ GENERATE SOUND", type="primary"):
                    new_clip = {
                        "id": random.randint(1000, 9999),
                        "timestamp": datetime.now().strftime("%H:%M"),
                        "actor": actor,
                        "vibe": selected_vibe,
                        "lang": lang,
                        "script": st.session_state.script_content
                    }
                    st.session_state.clips.insert(0, new_clip)
                    st.success(f"Clip Recorded: {actor}")
                    st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
            with c2:
                if st.button("🔄 REFRESH PERFORMANCE"): 
                    st.session_state.voice_seed = random.randint(1000, 9999); st.toast("New nuance generated!")

        with col_t:
            st.subheader("🪄 Tone Sculptor")
            pitch = st.slider("Deepen ➔ Brighten", -35, 35, 0)
            tempo = st.slider("Tempo (Speed)", 0.5, 2.0, 1.0)
            stability = st.slider("Vibe Stability", 0.0, 1.0, 0.6)
            st.text_input("Special Requirements", placeholder="e.g. 'Echo effect'...")

    with tab_edit:
        st.subheader("🛠️ Clip Sequence Manager")
        if not st.session_state.clips:
            st.info("No clips recorded yet. Head to Production to start.")
        else:
            for idx, clip in enumerate(st.session_state.clips):
                with st.container():
                    st.markdown(f'''
                    <div class="clip-card">
                        <b>[{clip['timestamp']}] {clip['actor']}</b><br>
                        <small>{clip['lang']} | {clip['vibe']}</small><br>
                        <i>"{clip['script'][:50]}..."</i>
                    </div>
                    ''', unsafe_allow_html=True)
                    
                    ec1, ec2, ec3, ec4, ec5 = st.columns([1, 1, 1, 1, 1])
                    if ec1.button("🗑️", key=f"del_{clip['id']}", help="Delete Clip"):
                        st.session_state.clips.pop(idx); st.rerun()
                    
                    if ec2.button("🔼", key=f"up_{clip['id']}", help="Move Up"):
                        if idx > 0:
                            st.session_state.clips[idx], st.session_state.clips[idx-1] = st.session_state.clips[idx-1], st.session_state.clips[idx]
                            st.rerun()
                    
                    if ec3.button("🔽", key=f"down_{clip['id']}", help="Move Down"):
                        if idx < len(st.session_state.clips) - 1:
                            st.session_state.clips[idx], st.session_state.clips[idx+1] = st.session_state.clips[idx+1], st.session_state.clips[idx]
                            st.rerun()
                    
                    if ec4.button("📥", key=f"imp_{clip['id']}", help="Import to Editor"):
                        st.session_state.script_content = clip['script']
                        st.success("Script restored to Production tab!")
                        st.rerun()
                    
                    if ec5.button("💾", key=f"save_{clip['id']}", help="Export Clip"):
                        st.toast("Ready for download...")

            st.divider()
            st.subheader("📤 Global Export")
            format_type = st.radio("Format:", ["MP3", "WAV"], horizontal=True)
            if st.button("🚀 EXPORT ALL CLIPS"): st.balloons()

    with tab_guide:
        st.subheader("📖 Director's Cheat Sheet")
        st.markdown("""
        **1. Tone Sculpting:**
        - **Deepen (-25):** Essential for 'Old folks', 'Evil', 'Growling', or 'Beastly' vibes.
        - **Brighten (+20):** Best for 'Kids', 'Animal chicks', or 'Playful' marketing.

        **2. The Clip Manager (Edit Panel):**
        - **🗑️ Delete:** Remove unwanted takes immediately.
        - **🔼/🔽 Reorder:** Arrange your clips for a final sequence.
        - **📥 Import:** Found a perfect vibe but need to change one word? Import the script back to the editor.

        **3. Phonetics:**
        - *Director Tip:* Spell for sound, not grammar. **Husna** ➔ *Hoo-snah*.
        """)

if __name__ == "__main__": main()