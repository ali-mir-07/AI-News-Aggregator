import streamlit as st
import config

def apply_custom_css():
    """Applies custom CSS from the assets/style.css file."""
    with open(config.CSS_PATH) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    
    # Background Elements
    st.markdown("""
    <div class="cyber-bg"></div>
    <div class="grid-overlay"></div>
    """, unsafe_allow_html=True)

def render_header():
    """Renders the animated header and status bar."""
    st.markdown(f"""
    <div class="main-title-container">
        <div class="main-title">{config.APP_ICON} {config.APP_TITLE}</div>
        <div class="subtitle">Intelligence • Analysis • Awareness</div>
    </div>
    
    <div class="status-bar">
        <div class="status-item">
            <div class="status-dot active"></div>
            <span>Systems Online</span>
        </div>
        <div class="status-item">
            <div class="status-dot standby"></div>
            <span>Multi-Source Feed</span>
        </div>
        <div class="status-item">
            <div class="status-dot standby"></div>
            <span>AI Processing Ready</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar():
    """Renders the control center sidebar and returns user inputs."""
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-header">
            ⚡ CONTROL CENTER
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="control-group">
            <div class="control-label">🎯 Target Topic</div>
        </div>
        """, unsafe_allow_html=True)
        topic = st.text_input("", config.DEFAULT_TOPIC, label_visibility="collapsed", key="topic_input")
        
        st.markdown("""
        <div class="control-group">
            <div class="control-label">📅 Date Range</div>
        </div>
        """, unsafe_allow_html=True)
        
        from datetime import date
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("Start", date.today().replace(day=1), label_visibility="collapsed")
        with col2:
            end_date = st.date_input("End", date.today(), label_visibility="collapsed")
        
        st.markdown("<br>", unsafe_allow_html=True)
        generate = st.button("🚀 INITIATE ANALYSIS", use_container_width=True)
        
        st.markdown(f"""
        <br>
        <div class="control-group" style="text-align: center;">
            <div style="font-family: 'Orbitron', sans-serif; font-size: 10px; color: #64748b; letter-spacing: 2px;">
                POWERED BY
            </div>
            <div style="font-family: 'Orbitron', sans-serif; font-size: 14px; color: #00f5ff; margin-top: 5px;">
                NEURAL ENGINE v2.0
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        return topic, start_date, end_date, generate

def render_loading():
    """Renders the loading animation."""
    return st.empty().markdown("""
    <div class="loading-container">
        <div class="loading-spinner"></div>
        <div class="loading-text">SCANNING INTELLIGENCE SOURCES...</div>
    </div>
    """, unsafe_allow_html=True)

def render_metrics(news_count):
    """Renders the metrics grid."""
    st.markdown(f"""
    <div class="metrics-grid">
        <div class="metric-card">
            <div class="metric-value">{news_count}</div>
            <div class="metric-label">Sources Analyzed</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{min(config.DISPLAY_ARTICLES_COUNT, news_count)}</div>
            <div class="metric-label">Key Articles</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">AI</div>
            <div class="metric-label">Processing Mode</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">LIVE</div>
            <div class="metric-label">Data Status</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_news_card(idx, article, summary):
    """Renders a single news article card."""
    delay = idx * 0.1
    st.markdown(f"""
    <div class="news-card" style="animation-delay: {delay}s;">
        <div class="card-number">{idx:02d}</div>
        <div class="source-badge">
            <div class="source-icon"></div>
            {article['source']}
        </div>
        <div class="card-title">{article['title']}</div>
        <div class="card-summary">{summary}</div>
    </div>
    """, unsafe_allow_html=True)

def render_situation_report(situation):
    """Renders the situation assessment section."""
    st.markdown(f"""
    <div class="overview-container">
        <div class="overview-header">
            <div class="overview-icon">📊</div>
            <div>
                <div class="overview-label">Strategic Overview</div>
            </div>
        </div>
        <div class="overview-text">
            {situation}
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_welcome():
    """Renders the initial welcome state."""
    st.markdown("""
    <div style="text-align: center; padding: 80px 20px;">
        <div style="font-size: 80px; margin-bottom: 30px;">🛰️</div>
        <div style="font-family: 'Orbitron', sans-serif; font-size: 24px; color: #ffffff; margin-bottom: 15px;">
            AWAITING MISSION PARAMETERS
        </div>
        <div style="font-family: 'Rajdhani', sans-serif; font-size: 16px; color: #64748b; max-width: 500px; margin: 0 auto;">
            Configure your analysis parameters in the control center and initiate the intelligence scan to begin.
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_footer():
    """Renders the application footer."""
    st.markdown("""
    <div class="footer">
        <div class="footer-text">
            <span class="footer-highlight">◆</span> 
            AI-POWERED SITUATION AWARENESS SYSTEM 
            <span class="footer-highlight">◆</span>
            <br><br>
            <span style="font-size: 12px;">NEURAL INTELLIGENCE PLATFORM • REAL-TIME ANALYSIS • SECURE OPERATION</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
