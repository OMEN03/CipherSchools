import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import streamlit as st
import pandas as pd
import json
from agent.pipeline import ReviewPipeline
from utils.helpers import format_severity_badge, format_confidence_badge

st.set_page_config(page_title="AI Code Review Agent", layout="wide")

def main():
    st.title("🤖 AI Code Review Agent")
    st.markdown("Powered by Llama 3.3 70B via Groq")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        groq_api_key = st.text_input("Groq API Key", type="password", help="Get from console.groq.com")
        repo_url = st.text_input("GitHub Repo URL", placeholder="https://github.com/user/repo")
        
        if st.button("🚀 Start Review", type="primary"):
            if not groq_api_key or not repo_url:
                st.error("Please provide API key and repo URL")
            else:
                run_review(repo_url, groq_api_key)
    
    # Main content
    if "comments" in st.session_state and st.session_state.comments:
        display_results(st.session_state.comments)
    else:
        st.info("👈 Enter your Groq API key and GitHub repo URL to start")

def run_review(repo_url, api_key):
    """Execute review pipeline"""
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    def update_progress(msg):
        status_text.text(msg)
    
    try:
        pipeline = ReviewPipeline(api_key)
        comments = pipeline.run(repo_url, update_progress)
        pipeline.cleanup()
        
        st.session_state.comments = comments
        progress_bar.progress(100)
        status_text.success(f"✅ Review complete! Found {len(comments)} comments")
    except Exception as e:
        st.error(f"❌ Error: {e}")

def display_results(comments):
    """Display review results with filters"""
    st.header(f"📊 Review Results ({len(comments)} issues)")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        severity_filter = st.multiselect("Severity", ["critical", "high", "medium", "low"], default=["critical", "high", "medium", "low"])
    with col2:
        category_filter = st.multiselect("Category", ["bug", "security", "performance", "style", "maintainability"], default=["bug", "security", "performance", "style", "maintainability"])
    with col3:
        confidence_threshold = st.slider("Min Confidence", 0, 100, 70)
    
    # Filter comments
    filtered = [c for c in comments if c['severity'] in severity_filter and c['category'] in category_filter and c['confidence'] >= confidence_threshold]
    
    # High confidence issues
    high_conf = [c for c in filtered if c['confidence'] >= 70]
    low_conf = [c for c in filtered if c['confidence'] < 70]
    
    if high_conf:
        st.subheader(f"✅ High Confidence Issues ({len(high_conf)})")
        display_comments_table(high_conf)
    
    if low_conf:
        st.subheader(f"⚠️ Low Confidence - Verify These ({len(low_conf)})")
        display_comments_table(low_conf)
    
    # Download options
    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.download_button("📥 Download JSON", json.dumps(filtered, indent=2), "review.json", "application/json")
    with col2:
        df = pd.DataFrame(filtered)
        st.download_button("📥 Download CSV", df.to_csv(index=False), "review.csv", "text/csv")

def display_comments_table(comments):
    """Display comments in expandable cards"""
    for c in comments:
        with st.expander(f"{format_severity_badge(c['severity'])} {c['category'].upper()} - {c['function_name']} (Line {c['line_number']}) {format_confidence_badge(c['confidence'])} {c['confidence']}%"):
            st.markdown(f"**File:** `{c['file_path']}`")
            st.markdown(f"**Issue:** {c['comment']}")
            st.markdown(f"**Suggestion:** {c['suggestion']}")

if __name__ == "__main__":
    main()
