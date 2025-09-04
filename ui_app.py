import streamlit as st
import base64

# --- Page Configuration ---
st.set_page_config(
    page_title="IC Markets AI Assistant",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Styling ---
# This CSS is crucial to match the screenshot's design precisely.
# It handles the dark theme, gradient, and button styles.
st.markdown("""
<style>
    /* Use a custom font and set the overall dark theme */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    body, [data-testid="stAppViewContainer"] {
        background-color: #0c0d12 !important;
        font-family: 'Inter', sans-serif !important;
        color: #d1d5db !important;
    }
    
    /* Main container styling with the gradient background from the screenshot */
    [data-testid="stAppViewBlockContainer"] {
        background: linear-gradient(135deg, #18191f 0%, #1d2a23 100%) !important;
        border-radius: 0px !important; /* No rounded corners */
        box-shadow: 0 10px 20px rgba(0,0,0,0.3);
        padding-top: 2rem !important;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #14151a !important;
        border-right: 1px solid #2d313d !important;
        padding: 24px !important;
        box-shadow: 5px 0 15px rgba(0,0,0,0.3) !important;
    }
    
    /* Custom New Chat button style */
    [data-testid="stSidebar"] button {
        background-color: #00e657 !important;
        color: black !important;
        font-weight: 600 !important;
        border-radius: 9999px !important; /* Fully rounded */
        border: none !important;
        padding-top: 12px !important;
        padding-bottom: 12px !important;
        padding-left: 16px !important;
        padding-right: 16px !important;
        width: 100%;
        transition: background-color 0.3s, box-shadow 0.3s;
    }
    [data-testid="stSidebar"] button:hover {
        background-color: #00cc4c !important;
        box-shadow: 0 0 15px #00e65760;
    }
    
    /* Chat input area styling */
    [data-testid="stChatInput"] {
        background-color: #1e2025 !important;
        border-radius: 20px !important; /* Slightly rounded */
        padding: 8px 16px !important;
        border: 1px solid transparent !important;
        transition: border-color 0.3s;
    }
    [data-testid="stChatInput"] input {
        background-color: transparent !important;
        color: #d1d5db !important;
    }
    
    /* Chat message styling */
    .stChatMessage {
        background-color: transparent !important;
        color: #d1d5db !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
    
    /* Remove default Streamlit header and other unwanted elements */
    [data-testid="stHeader"], [data-testid="stToolbar"], .eczjsme1 {
        visibility: hidden;
        height: 0px;
    }
    
    /* Style for the "RECENT" and "Settings" text in the sidebar */
    .sidebar-label {
        color: #6b7280;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }

    .settings-link {
        display: flex;
        align-items: center;
        padding: 12px;
        color: #9ca3af;
        text-decoration: none;
        transition: color 0.2s, background-color 0.2s;
    }
    .settings-link:hover {
        color: #00e657;
        background-color: #2d313d;
        border-radius: 8px;
    }

    /* Style the main title */
    .main-title {
        color: white;
        font-size: 2.25rem;
        font-weight: 300;
        letter-spacing: -0.025em;
        margin-bottom: 2rem;
    }

    /* Style the initial greeting text */
    .greeting-container {
        text-align: center;
        margin-bottom: 2rem;
        color: #9ca3af;
    }
    .greeting-title {
        color: white;
        font-weight: 500;
        font-size: 1.25rem;
    }
</style>
""", unsafe_allow_html=True)

# --- Sidebar Content ---
with st.sidebar:
    # Logo
    st.image("https://placehold.co/150x50/14151a/00e657?text=IC Markets Logo", width=150)
    
    # New Chat Button
    st.button("➕ New Chat", use_container_width=True)
    
    # Recent Chats
    st.markdown("<p class='sidebar-label'>RECENT</p>", unsafe_allow_html=True)
    # The actual list of chats would go here, dynamically generated
    st.markdown("<ul><li><a href='#'>Example Chat 1</a></li><li><a href='#'>Example Chat 2</a></li></ul>", unsafe_allow_html=True)
    
    # Settings Link
    st.markdown(
        """
        <a href="#" class="settings-link">
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" style="width:24px; height:24px; margin-right: 8px;">
                <path stroke-linecap="round" stroke-linejoin="round" d="M12 21a9 9 0 007.828-4.572.75.75 0 00-.776-.948A7.502 7.502 0 0112 18a7.5 7.5 0 01-6.952-4.572.75.75 0 00-.776.948A9 9 0 0012 21zM5.5 12h-1a.75.75 0 000 1.5h1a.75.75 0 000-1.5zM18.5 12h1a.75.75 0 000 1.5h-1a.75.75 0 000-1.5zM12 3a9 9 0 00-7.828 4.572.75.75 0 00.776.948A7.502 7.502 0 0112 6a7.5 7.5 0 016.952 4.572.75.75 0 00.776-.948A9 9 0 0012 3z" />
            </svg>
            Settings
        </a>
        """,
        unsafe_allow_html=True
    )

# --- Main Content Area ---
st.markdown("<h1 class='main-title'>IC Markets AI Assistant</h1>", unsafe_allow_html=True)

# Notification icon
col1, col2 = st.columns([1, 15])
with col2:
    st.markdown(
        """
        <div style="text-align: right; margin-top: -6rem;">
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" style="width: 24px; height: 24px; color: #9ca3af;">
                <path stroke-linecap="round" stroke-linejoin="round" d="M14.857 17.082a23.848 23.848 0 005.454-1.31A8.967 8.967 0 0118 9.75v-.7V9A6 6 0 006 9v.75a8.967 8.967 0 01-2.312 6.022c1.733.64 3.56 1.065 5.455 1.31m5.714 0a24.255 24.255 0 01-5.714 0m5.714 0a3 3 0 11-5.714 0" />
            </svg>
        </div>
        """,
        unsafe_allow_html=True
    )

# --- Chat Logic ---
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    
# Display initial greeting
if not st.session_state.messages:
    st.markdown(
        """
        <div class="greeting-container">
            <p class="greeting-title">Hello there! 👋</p>
            <p>How can I assist you with your trading today?</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept user input
if prompt := st.chat_input("Enter your prompt here..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.write(prompt)

    # Simulate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # This is where your AI model would be called
            response = f"This is a simulated response to your question: '{prompt}'"
            st.write(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

