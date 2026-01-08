# Smart Math Library - Google Colab Script
# Copy and paste this entire code into a single Google Colab cell

# ============================================================================
# INSTALLATION & SETUP
# ============================================================================

# Install all required packages
!pip install -q streamlit sentence-transformers PyMuPDF pillow numpy

# Install localtunnel for public access
!npm install -g localtunnel

# ============================================================================
# CREATE STREAMLIT APP
# ============================================================================

# Write the Streamlit app to a file
app_code = '''
import streamlit as st
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer
import numpy as np
from PIL import Image
import io
import tempfile
import os

# Page configuration
st.set_page_config(
    page_title="Smart Math Library",
    page_icon="📚",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .search-result {
        border: 2px solid #1f77b4;
        border-radius: 10px;
        padding: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'pdf_processed' not in st.session_state:
    st.session_state.pdf_processed = False
if 'embeddings' not in st.session_state:
    st.session_state.embeddings = None
if 'page_texts' not in st.session_state:
    st.session_state.page_texts = []
if 'page_images' not in st.session_state:
    st.session_state.page_images = []
if 'model' not in st.session_state:
    st.session_state.model = None

@st.cache_resource
def load_model():
    """Load the sentence transformer model (cached)"""
    return SentenceTransformer('all-MiniLM-L6-v2')

def extract_pdf_data(pdf_file):
    """Extract text and render images from each page of the PDF"""
    page_texts = []
    page_images = []

    # Save uploaded file to temporary location
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
        tmp_file.write(pdf_file.read())
        tmp_path = tmp_file.name

    try:
        # Open PDF with PyMuPDF
        doc = fitz.open(tmp_path)

        progress_bar = st.progress(0)
        status_text = st.empty()

        for page_num in range(len(doc)):
            status_text.text(f"Processing page {page_num + 1} of {len(doc)}...")

            page = doc[page_num]

            # Extract text from page
            text = page.get_text()
            page_texts.append(text)

            # Render page as image
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom for better quality
            img_data = pix.tobytes("png")
            img = Image.open(io.BytesIO(img_data))
            page_images.append(img)

            # Update progress
            progress_bar.progress((page_num + 1) / len(doc))

        doc.close()
        progress_bar.empty()
        status_text.empty()

    finally:
        # Clean up temporary file
        os.unlink(tmp_path)

    return page_texts, page_images

def create_embeddings(texts, model):
    """Create semantic embeddings for all page texts"""
    with st.spinner("Creating semantic embeddings..."):
        embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings

def search_pages(query, embeddings, model, top_k=5):
    """Search for pages most relevant to the query"""
    # Encode the query
    query_embedding = model.encode([query])[0]

    # Calculate cosine similarity
    similarities = np.dot(embeddings, query_embedding) / (
        np.linalg.norm(embeddings, axis=1) * np.linalg.norm(query_embedding)
    )

    # Get top k results
    top_indices = np.argsort(similarities)[-top_k:][::-1]
    top_scores = similarities[top_indices]

    return top_indices, top_scores

# ============================================================================
# MAIN APP INTERFACE
# ============================================================================

st.markdown('<h1 class="main-header">📚 Smart Math Library</h1>', unsafe_allow_html=True)
st.markdown("### Semantic search through your PDF books using AI")

# Sidebar for PDF upload
with st.sidebar:
    st.header("📤 Upload PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=['pdf'],
        help="Upload a math textbook or any PDF document"
    )

    if uploaded_file is not None:
        st.success(f"✅ Loaded: {uploaded_file.name}")

        if st.button("🔄 Process PDF", type="primary"):
            # Load model
            if st.session_state.model is None:
                st.session_state.model = load_model()

            # Extract PDF data
            st.info("Extracting text and rendering pages...")
            page_texts, page_images = extract_pdf_data(uploaded_file)

            # Create embeddings
            st.info("Creating semantic embeddings...")
            embeddings = create_embeddings(page_texts, st.session_state.model)

            # Store in session state
            st.session_state.page_texts = page_texts
            st.session_state.page_images = page_images
            st.session_state.embeddings = embeddings
            st.session_state.pdf_processed = True

            st.success(f"✅ Processed {len(page_texts)} pages!")
            st.rerun()

    if st.session_state.pdf_processed:
        st.divider()
        st.metric("Total Pages", len(st.session_state.page_texts))
        st.info("Ready to search! Use the search bar below.")

# Main content area
if not st.session_state.pdf_processed:
    st.info("👈 Please upload a PDF and click 'Process PDF' to get started.")

    # Show example
    with st.expander("ℹ️ How it works"):
        st.markdown("""
        1. **Upload** your math textbook or PDF document
        2. **Process** - The app extracts text and creates semantic embeddings for each page
        3. **Search** - Type any concept (e.g., "trigonometry functions", "derivatives", "linear algebra")
        4. **View** - See the actual page images that match your search!

        **Technology:**
        - 🔍 Semantic search using Sentence Transformers (all-MiniLM-L6-v2)
        - 📄 PDF processing with PyMuPDF
        - 🖼️ High-quality page rendering
        - 🆓 100% FREE - No API keys needed!
        """)
else:
    # Search interface
    st.header("🔍 Search Your Library")

    col1, col2 = st.columns([4, 1])

    with col1:
        query = st.text_input(
            "What are you looking for?",
            placeholder="e.g., trigonometry functions, derivatives, linear algebra...",
            label_visibility="collapsed"
        )

    with col2:
        num_results = st.selectbox("Results", [3, 5, 10], index=1)

    if query:
        # Perform search
        top_indices, top_scores = search_pages(
            query,
            st.session_state.embeddings,
            st.session_state.model,
            top_k=num_results
        )

        st.success(f"Found {len(top_indices)} relevant pages for: **{query}**")

        # Display results
        for rank, (idx, score) in enumerate(zip(top_indices, top_scores), 1):
            with st.container():
                st.markdown(f"### 🏆 Result #{rank} - Page {idx + 1}")
                st.markdown(f"**Relevance Score:** {score:.4f}")

                # Create two columns: image and text preview
                col_img, col_text = st.columns([2, 1])

                with col_img:
                    st.image(
                        st.session_state.page_images[idx],
                        caption=f"Page {idx + 1}",
                        use_container_width=True
                    )

                with col_text:
                    st.markdown("**Text Preview:**")
                    text_preview = st.session_state.page_texts[idx][:500]
                    if len(st.session_state.page_texts[idx]) > 500:
                        text_preview += "..."
                    st.text_area(
                        "Preview",
                        text_preview,
                        height=400,
                        label_visibility="collapsed"
                    )

                st.divider()
    else:
        st.info("💡 Enter a search query to find relevant pages in your PDF.")

        # Show sample pages
        with st.expander("📖 Preview first 3 pages"):
            for i in range(min(3, len(st.session_state.page_images))):
                st.image(
                    st.session_state.page_images[i],
                    caption=f"Page {i + 1}",
                    use_container_width=True
                )

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Smart Math Library | Powered by Sentence Transformers & PyMuPDF | 100% Free</p>
</div>
""", unsafe_allow_html=True)
'''

# Write the app to a file
with open('smart_math_library.py', 'w') as f:
    f.write(app_code)

print("✅ Streamlit app created!")

# ============================================================================
# RUN STREAMLIT WITH LOCALTUNNEL
# ============================================================================

# Create a script to run Streamlit in the background and expose via localtunnel
run_script = '''#!/bin/bash
streamlit run smart_math_library.py --server.port 8501 --server.headless true &
sleep 10
lt --port 8501
'''

with open('run_app.sh', 'w') as f:
    f.write(run_script)

import os
os.chmod('run_app.sh', 0o755)

print("""
╔══════════════════════════════════════════════════════════════╗
║         SMART MATH LIBRARY - READY TO LAUNCH!               ║
╔══════════════════════════════════════════════════════════════╗

To start the app with a public URL for your iPad:

1. Run this command:
   !./run_app.sh

2. You'll see a URL like: https://xxxxx.loca.lt
3. Copy that URL and open it on your iPad!
4. On first visit, click "Click to Continue"

Note: The localtunnel URL changes each time you run it.
      Keep the Colab cell running while you use the app.

╚══════════════════════════════════════════════════════════════╝
""")

# Alternative: Run directly (uncomment to auto-start)
# !streamlit run smart_math_library.py --server.port 8501 --server.headless true &
# !npx localtunnel --port 8501
