# 📚 Smart Math Library - Google Colab

A powerful, 100% FREE semantic search tool for PDF textbooks using AI. Upload your math books and search by concepts, not just keywords!

## ✨ Features

- 🔍 **Semantic Search**: Find pages by meaning, not just keyword matching
- 📄 **PDF Processing**: Extracts text and renders high-quality page images
- 🖼️ **Visual Results**: Shows actual page images from your PDFs
- 🌐 **Public Access**: Use localtunnel to access from your iPad or any device
- 🆓 **100% Free**: No API keys, no subscriptions, no limitations

## 🚀 Quick Start

### Option 1: Run in Google Colab (Recommended)

1. **Open Google Colab**: Go to [colab.research.google.com](https://colab.research.google.com)

2. **Create a new notebook**

3. **Copy and paste** the entire content of `smart_math_library_colab.py` into a single cell

4. **Run the cell** (Ctrl+Enter or Shift+Enter)

5. **After installation completes**, run the app:
   ```python
   !./run_app.sh
   ```

6. **Copy the localtunnel URL** (looks like: `https://xxxxx.loca.lt`)

7. **Open on your iPad** or any device - you'll see a "Click to Continue" button on first visit

### Option 2: Direct Run (Alternative)

Instead of `!./run_app.sh`, you can run:

```python
!streamlit run smart_math_library.py --server.port 8501 --server.headless true &
!npx localtunnel --port 8501
```

## 📖 How to Use

1. **Upload PDF**: Click "Browse files" in the sidebar and select your math textbook

2. **Process**: Click "Process PDF" button (this may take a minute for large books)

3. **Search**: Type any concept in the search bar:
   - "trigonometry functions"
   - "derivatives and integrals"
   - "linear algebra matrices"
   - "pythagorean theorem"

4. **View Results**: See the actual page images ranked by relevance!

## 🛠️ Technology Stack

- **Sentence Transformers**: `all-MiniLM-L6-v2` model for semantic embeddings
- **PyMuPDF (fitz)**: Fast PDF text extraction and rendering
- **Streamlit**: Beautiful web interface
- **LocalTunnel**: Public URL generation for remote access
- **NumPy**: Efficient similarity calculations

## 💡 Tips

- **First Use**: Localtunnel URLs require clicking "Click to Continue" on first visit
- **Keep Running**: Keep the Colab cell running while using the app
- **Large PDFs**: Processing may take 1-2 minutes for books with 200+ pages
- **Search Tips**: Use natural language - describe what you're looking for
- **iPad Access**: Save the localtunnel URL as a bookmark for quick access

## 🔧 Troubleshooting

**App not loading?**
- Make sure the Colab cell is still running
- Try refreshing the localtunnel URL
- Check that all packages installed successfully

**PDF not processing?**
- Ensure the PDF is not password-protected
- Try a smaller PDF first to test the setup

**Slow performance?**
- Google Colab free tier has resource limits
- Processing speed depends on PDF size

## 📝 Example Searches

For a Calculus textbook:
- "derivative rules"
- "integration techniques"
- "chain rule examples"

For a Linear Algebra book:
- "eigenvalues and eigenvectors"
- "matrix multiplication"
- "vector spaces"

For a Trigonometry book:
- "sine cosine tangent"
- "unit circle"
- "trigonometric identities"

## 🌟 Why This Works

Traditional PDF search uses exact keyword matching. This app uses **semantic embeddings** - it understands that "finding derivatives" and "differentiation techniques" are related concepts, even with different words.

The `all-MiniLM-L6-v2` model converts each page into a mathematical representation (embedding) that captures its meaning. When you search, your query is converted to the same representation, and we find pages with similar meanings using cosine similarity.

## 📄 License

This project is open source and free to use for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this project!

---

**Made with ❤️ for students and learners everywhere**
