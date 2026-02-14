import streamlit as st
import time
import config
from services.news_fetcher import fetch_all_news
from services.summarizer import summarize_text
from services.situation_report import generate_situation_summary
from utils.date_utils import format_date
from ui.components import (
    apply_custom_css, 
    render_header, 
    render_sidebar, 
    render_loading, 
    render_metrics, 
    render_news_card, 
    render_situation_report, 
    render_welcome, 
    render_footer
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout=config.LAYOUT,
    initial_sidebar_state="expanded"
)

# ---------------- APPLY STYLES ----------------
apply_custom_css()

# ---------------- HEADER ----------------
render_header()

# ---------------- SIDEBAR ----------------
topic, start_date, end_date, generate = render_sidebar()

# ---------------- MAIN LOGIC ----------------
if generate:
    # Progress indicator
    loading_placeholder = render_loading()
    
    try:
        # Fetch news
        news = fetch_all_news(
            topic,
            format_date(start_date),
            format_date(end_date)
        )
        
        loading_placeholder.empty()
        
        if not news:
            st.warning("No intelligence data retrieved. Please check your parameters or connection.")
        else:
            # Metrics
            render_metrics(len(news))
            
            # Headlines Section
            st.markdown('<div class="section-title">📡 INTELLIGENCE BRIEFING</div>', unsafe_allow_html=True)
            
            summaries = []
            
            # Display limited articles for performance
            display_count = min(config.DISPLAY_ARTICLES_COUNT, len(news))
            for idx, article in enumerate(news[:display_count], 1):
                summary = summarize_text(article["content"])
                summaries.append(summary)
                render_news_card(idx, article, summary)
            
            # Situation Overview
            st.markdown('<div class="section-title">🎯 SITUATION ASSESSMENT</div>', unsafe_allow_html=True)
            
            if summaries:
                situation = generate_situation_summary(summaries)
                render_situation_report(situation)
            else:
                st.info("Insufficient data for situation assessment.")
                
    except Exception as e:
        loading_placeholder.empty()
        st.error(f"CRITICAL ERROR IN NEURAL ENGINE: {str(e)}")
        st.info("Check logs or configuration for details.")

else:
    # Welcome state
    render_welcome()

# ---------------- FOOTER ----------------
render_footer()