# 🤖 AI News Aggregator

![Python](https://img.shields.io/badge/Python-42.5%25-blue)
![CSS](https://img.shields.io/badge/CSS-57.5%25-purple)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Status](https://img.shields.io/badge/Status-Active-success)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A powerful, intelligent news aggregation platform that curates, filters, and displays the latest artificial intelligence news from multiple sources in one centralized location. Built with Python and Streamlit, this application provides real-time updates, smart filtering, and a beautiful user interface to keep you informed about the rapidly evolving AI landscape.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Demo](#-demo)
- [Technology Stack](#-technology-stack)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Integration](#-api-integration)
- [Customization](#-customization)
- [News Sources](#-news-sources)
- [Features in Detail](#-features-in-detail)
- [Performance](#-performance)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [Future Roadmap](#-future-roadmap)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🌟 Overview

In the fast-paced world of artificial intelligence, staying up-to-date with the latest developments, research papers, breakthrough technologies, and industry trends can be overwhelming. The **AI News Aggregator** solves this problem by:

- **Centralizing** AI news from multiple trusted sources
- **Filtering** content based on your interests and preferences
- **Summarizing** articles for quick consumption
- **Organizing** news by categories, sources, and relevance
- **Updating** in real-time to ensure you never miss important developments

Whether you're an AI researcher, developer, entrepreneur, or enthusiast, this tool helps you cut through the noise and focus on what matters most.

---

## ✨ Key Features

### 🎯 Core Functionality

- **Multi-Source Aggregation**: Fetch news from 20+ premium AI news sources
- **Real-Time Updates**: Automatic refresh to display the latest articles
- **Smart Filtering**: Filter by category, source, date range, and keywords
- **Article Summarization**: AI-powered summaries for quick reading
- **Sentiment Analysis**: Understand the tone and sentiment of news articles
- **Bookmark System**: Save articles for later reading
- **Search Functionality**: Full-text search across all aggregated content
- **Dark/Light Mode**: Toggle between themes for comfortable reading

### 🖥️ User Interface

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Card-Based Layout**: Clean, modern article cards with images
- **Sidebar Navigation**: Easy-to-use filters and controls
- **Infinite Scroll**: Smooth loading of articles as you scroll
- **Quick Preview**: Hover over articles for instant previews
- **Custom Themes**: Personalize colors and layouts

### 📊 Analytics & Insights

- **Trending Topics**: Visualize most discussed AI topics
- **Source Analytics**: Track which sources you read most
- **Reading Statistics**: Monitor your news consumption habits
- **Topic Clustering**: Group related articles automatically
- **Historical Trends**: View AI news trends over time

---

## 🎬 Demo

### Application States

```mermaid
stateDiagram-v2
    [*] --> Loading
    Loading --> Ready: Data Loaded
    Loading --> Error: Load Failed
    
    Ready --> Filtering: Apply Filters
    Ready --> Searching: Search Query
    Ready --> Reading: Select Article
    
    Filtering --> Processing: Update View
    Searching --> Processing: Execute Search
    Processing --> Ready: Results Ready
    
    Reading --> Bookmarking: Save Article
    Reading --> Sharing: Share Article
    Reading --> Ready: Close Article
    
    Bookmarking --> Ready: Bookmark Saved
    Sharing --> Ready: Share Complete
    
    Error --> Loading: Retry
    Error --> [*]: Exit
    
    Ready --> Refreshing: Manual Refresh
    Refreshing --> Loading: Fetch New Data
    
    note right of Ready
        Main application state
        User can interact with UI
    end note
    
    note right of Processing
        Data processing
        Show loading indicator
    end note
```

### User Journey Flow

```mermaid
flowchart TD
    A[User Visits App] --> B{First Time User?}
    B -->|Yes| C[Show Onboarding]
    B -->|No| D[Load Preferences]
    
    C --> E[Select Interests]
    E --> F[Choose Sources]
    F --> G[Save Profile]
    
    D --> H[Display Dashboard]
    G --> H
    
    H --> I{User Action}
    I -->|Browse| J[View Articles]
    I -->|Filter| K[Apply Filters]
    I -->|Search| L[Enter Query]
    
    K --> M[Update Results]
    L --> M
    M --> J
    
    J --> N{Interested?}
    N -->|Yes| O[Read Article]
    N -->|No| P[Scroll More]
    P --> J
    
    O --> Q{Engagement}
    Q -->|Like| R[Bookmark]
    Q -->|Share| S[Share on Social]
    Q -->|Discuss| T[Comment]
    
    R --> U[Save to Profile]
    S --> V[Generate Share Link]
    T --> W[Open Discussion]
    
    U --> H
    V --> H
    W --> H
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style H fill:#7ED321,stroke:#333,stroke-width:2px
    style O fill:#F5A623,stroke:#333,stroke-width:2px
    style R fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
```

### Screenshots

```
[Main Dashboard]
┌─────────────────────────────────────────────────────────┐
│  🤖 AI News Aggregator              🔍 Search  🔔 ⚙️    │
├─────────────────────────────────────────────────────────┤
│  📰 Latest AI News                    Filters ▼         │
│                                                          │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐       │
│  │ [IMAGE]    │  │ [IMAGE]    │  │ [IMAGE]    │       │
│  │ Article 1  │  │ Article 2  │  │ Article 3  │       │
│  │ Source·Time│  │ Source·Time│  │ Source·Time│       │
│  └────────────┘  └────────────┘  └────────────┘       │
│                                                          │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐       │
│  │ [IMAGE]    │  │ [IMAGE]    │  │ [IMAGE]    │       │
│  │ Article 4  │  │ Article 5  │  │ Article 6  │       │
│  │ Source·Time│  │ Source·Time│  │ Source·Time│       │
│  └────────────┘  └────────────┘  └────────────┘       │
└─────────────────────────────────────────────────────────┘
```

### Live Demo

🌐 **[Try the Live Demo](#)** *(Update with your deployed URL)*

---

## 🛠️ Technology Stack

### Frontend
- **Streamlit** `^1.30.0` - Interactive web application framework
- **HTML/CSS** - Custom styling and responsive design
- **JavaScript** - Dynamic interactions and animations

### Backend
- **Python** `^3.8` - Core programming language
- **Requests** `^2.31.0` - HTTP library for API calls
- **Beautiful Soup** `^4.12.0` - Web scraping (if needed)
- **Feedparser** `^6.0.10` - RSS feed parsing

### Data Processing
- **Pandas** `^2.0.0` - Data manipulation and analysis
- **NumPy** `^1.24.0` - Numerical computing
- **NLTK** / **spaCy** - Natural language processing
- **TextBlob** - Sentiment analysis

### APIs & Services
- **NewsAPI** - Primary news aggregation service
- **RSS Feeds** - Alternative news sources
- **Google News API** - Additional news coverage
- **Reddit API** - Community discussions (optional)

### Deployment
- **Streamlit Cloud** - Hosting and deployment
- **Docker** - Containerization (optional)
- **Heroku** / **AWS** - Alternative deployment options

---

## 🏗️ Architecture

### System Overview

```mermaid
graph TB
    subgraph "User Interface Layer"
        A[Dashboard] --> B[Streamlit Web App]
        C[Filters & Search] --> B
        D[Analytics View] --> B
    end
    
    subgraph "Application Layer"
        B --> E[app.py]
        E --> F[Request Handler]
        E --> G[State Management]
        E --> H[Response Generator]
    end
    
    subgraph "Services Layer"
        F --> I[News Fetcher Service]
        F --> J[Summarizer Service]
        F --> K[Analyzer Service]
        F --> L[Bookmark Manager]
        
        I --> M[API Calls]
        I --> N[RSS Parser]
        J --> O[NLP Engine]
        J --> P[Text Extraction]
        K --> Q[Sentiment Analysis]
        K --> R[Topic Clustering]
    end
    
    subgraph "Utilities Layer"
        M --> S[Data Cleaner]
        M --> T[Cache Manager]
        M --> U[Formatters]
        M --> V[Validators]
    end
    
    subgraph "External Services"
        S --> W[NewsAPI]
        S --> X[RSS Feeds]
        S --> Y[Google News API]
        S --> Z[Reddit API]
    end
    
    style B fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#50E3C2,stroke:#333,stroke-width:2px
    style I fill:#F5A623,stroke:#333,stroke-width:2px
    style J fill:#F5A623,stroke:#333,stroke-width:2px
    style K fill:#F5A623,stroke:#333,stroke-width:2px
    style W fill:#7ED321,stroke:#333,stroke-width:2px
    style X fill:#7ED321,stroke:#333,stroke-width:2px
    style Y fill:#7ED321,stroke:#333,stroke-width:2px
```

### Data Flow Architecture

```mermaid
flowchart LR
    A[User Request] --> B{Request Type}
    B -->|Fetch News| C[News Fetcher]
    B -->|Search| D[Search Engine]
    B -->|Filter| E[Filter Service]
    
    C --> F[API Manager]
    F --> G[NewsAPI]
    F --> H[RSS Feeds]
    F --> I[Cache Check]
    
    I -->|Cache Hit| J[Return Cached Data]
    I -->|Cache Miss| K[Fetch Fresh Data]
    
    K --> L[Data Processor]
    L --> M[Clean & Normalize]
    M --> N[Sentiment Analysis]
    N --> O[Topic Extraction]
    O --> P[Store in Cache]
    
    J --> Q[Render UI]
    P --> Q
    
    D --> Q
    E --> Q
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#F5A623,stroke:#333,stroke-width:2px
    style F fill:#50E3C2,stroke:#333,stroke-width:2px
    style L fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style Q fill:#7ED321,stroke:#333,stroke-width:2px
```

### Component Interaction Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant App as Application
    participant NF as News Fetcher
    participant Cache as Cache Manager
    participant API as External APIs
    participant Analyzer as Content Analyzer
    
    U->>UI: Select filters & search
    UI->>App: Request articles
    App->>NF: Fetch news with filters
    
    NF->>Cache: Check cache
    alt Cache exists
        Cache-->>NF: Return cached data
    else Cache miss
        NF->>API: API request
        API-->>NF: JSON response
        NF->>Cache: Store in cache
    end
    
    NF->>Analyzer: Analyze content
    Analyzer->>Analyzer: Sentiment analysis
    Analyzer->>Analyzer: Topic extraction
    Analyzer-->>NF: Enriched data
    
    NF-->>App: Processed articles
    App->>UI: Render articles
    UI-->>U: Display results
    
    Note over U,Analyzer: Real-time processing with caching
```

### Feature Workflow

```mermaid
graph LR
    A[Article Source] --> B{Content Type}
    B -->|API| C[NewsAPI Parser]
    B -->|RSS| D[RSS Parser]
    B -->|Web| E[Web Scraper]
    
    C --> F[Data Normalizer]
    D --> F
    E --> F
    
    F --> G{Processing Pipeline}
    G --> H[Text Cleaning]
    G --> I[Image Extraction]
    G --> J[Metadata Parsing]
    
    H --> K[NLP Processing]
    I --> K
    J --> K
    
    K --> L[Sentiment Analysis]
    K --> M[Topic Extraction]
    K --> N[Summarization]
    
    L --> O[Enriched Article]
    M --> O
    N --> O
    
    O --> P[(Cache Storage)]
    O --> Q[UI Rendering]
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#F5A623,stroke:#333,stroke-width:2px
    style K fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style O fill:#7ED321,stroke:#333,stroke-width:2px
    style P fill:#50E3C2,stroke:#333,stroke-width:2px
```

### Deployment Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        A[Web Browser]
        B[Mobile Browser]
        C[Desktop App]
    end
    
    subgraph "CDN Layer"
        D[Cloudflare CDN]
        E[Static Assets]
    end
    
    subgraph "Application Layer"
        F[Streamlit Cloud]
        G[Load Balancer]
        H[App Instance 1]
        I[App Instance 2]
        J[App Instance N]
    end
    
    subgraph "Caching Layer"
        K[Redis Cache]
        L[Session Storage]
    end
    
    subgraph "External Services"
        M[NewsAPI]
        N[RSS Aggregator]
        O[Google News]
        P[Analytics Service]
    end
    
    subgraph "Storage Layer"
        Q[(PostgreSQL)]
        R[(MongoDB)]
        S[Object Storage]
    end
    
    A --> D
    B --> D
    C --> D
    D --> E
    D --> G
    
    G --> H
    G --> I
    G --> J
    
    H --> K
    I --> K
    J --> K
    
    H --> M
    H --> N
    H --> O
    I --> M
    I --> N
    I --> O
    
    K --> Q
    K --> R
    H --> S
    I --> S
    
    J --> P
    
    style F fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style G fill:#F5A623,stroke:#333,stroke-width:2px
    style K fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style M fill:#7ED321,stroke:#333,stroke-width:2px
    style N fill:#7ED321,stroke:#333,stroke-width:2px
    style O fill:#7ED321,stroke:#333,stroke-width:2px
```

---

## 📥 Installation

### Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** ([Download Python](https://www.python.org/downloads/))
- **pip** (comes with Python)
- **Git** ([Download Git](https://git-scm.com/downloads))
- **NewsAPI Key** (Free tier available at [newsapi.org](https://newsapi.org/))

### Step 1: Clone the Repository

```bash
git clone https://github.com/ali-mir-07/AI-News-Aggregator.git
cd AI-News-Aggregator
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Set Up Configuration

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# NewsAPI Configuration
NEWS_API_KEY=your_newsapi_key_here
NEWS_API_ENDPOINT=https://newsapi.org/v2/everything

# Application Settings
APP_TITLE=AI News Aggregator
APP_ICON=🤖
ARTICLES_PER_PAGE=20
REFRESH_INTERVAL=300  # seconds

# Optional: Other API Keys
GOOGLE_NEWS_API_KEY=your_google_api_key
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret

# Theme Settings
DEFAULT_THEME=light
ENABLE_DARK_MODE=true

# Feature Flags
ENABLE_SUMMARIZATION=true
ENABLE_SENTIMENT_ANALYSIS=true
ENABLE_BOOKMARKS=true
```

### Step 5: Verify Installation

```bash
python -c "import streamlit; print('Streamlit version:', streamlit.__version__)"
```

---

## ⚙️ Configuration

### Configuration File (`config.py`)

The `config.py` file contains all application settings:

```python
# API Configuration
NEWS_SOURCES = [
    'techcrunch',
    'the-verge',
    'wired',
    'ars-technica',
    'engadget',
    # Add more sources
]

# Search Keywords for AI News
AI_KEYWORDS = [
    'artificial intelligence',
    'machine learning',
    'deep learning',
    'neural networks',
    'GPT',
    'ChatGPT',
    'LLM',
    'generative AI',
    # Add more keywords
]

# Categories
CATEGORIES = {
    'All': '',
    'Research': 'research papers',
    'Industry': 'companies startups',
    'Products': 'products releases',
    'Ethics': 'ethics regulation',
    'Technology': 'algorithms models',
}

# UI Settings
PAGE_CONFIG = {
    'page_title': 'AI News Aggregator',
    'page_icon': '🤖',
    'layout': 'wide',
    'initial_sidebar_state': 'expanded',
}
```

---

## 🚀 Usage

### Basic Usage

#### Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

#### Alternative Port

```bash
streamlit run app.py --server.port 8080
```

### Advanced Usage

#### Run with Custom Configuration

```bash
streamlit run app.py -- --config custom_config.yaml
```

#### Run in Production Mode

```bash
streamlit run app.py --server.headless true --server.port 80
```

### Using the Application

1. **Select News Sources**: Use the sidebar to choose which sources to display
2. **Filter by Category**: Select AI-related categories (Research, Products, etc.)
3. **Search**: Use the search bar to find specific topics or keywords
4. **Set Date Range**: Filter articles by publication date
5. **View Article**: Click on any article card to read the full story
6. **Bookmark**: Click the bookmark icon to save articles for later
7. **Share**: Use the share button to share interesting articles
8. **Refresh**: Click the refresh button or wait for auto-refresh

---

## 📂 Project Structure

```
AI-News-Aggregator/
│
├── app.py                      # Main Streamlit application entry point
├── config.py                   # Configuration settings and constants
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create from .env.example)
├── .env.example               # Example environment variables
├── .gitignore                 # Git ignore rules
├── README.md                   # This file
├── LICENSE                     # MIT License
│
├── assets/                     # Static assets
│   ├── logo.png               # Application logo
│   ├── favicon.ico            # Browser favicon
│   ├── images/                # UI images and icons
│   └── fonts/                 # Custom fonts (if any)
│
├── services/                   # Service layer for business logic
│   ├── __init__.py
│   ├── news_fetcher.py        # Fetch news from APIs and RSS feeds
│   │   ├── fetch_from_newsapi()
│   │   ├── fetch_from_rss()
│   │   └── aggregate_sources()
│   │
│   ├── summarizer.py          # Article summarization service
│   │   ├── summarize_article()
│   │   ├── extract_key_points()
│   │   └── generate_tldr()
│   │
│   ├── analyzer.py            # Sentiment and topic analysis
│   │   ├── analyze_sentiment()
│   │   ├── extract_topics()
│   │   └── cluster_articles()
│   │
│   └── bookmark_manager.py    # Bookmark management
│       ├── save_bookmark()
│       ├── load_bookmarks()
│       └── remove_bookmark()
│
├── ui/                         # UI components
│   ├── __init__.py
│   ├── header.py              # Header component with logo and navigation
│   ├── sidebar.py             # Sidebar with filters and controls
│   ├── article_card.py        # Article card component
│   ├── search_bar.py          # Search functionality
│   ├── pagination.py          # Pagination controls
│   └── footer.py              # Footer component
│
├── utils/                      # Utility functions
│   ├── __init__.py
│   ├── data_cleaner.py        # Data cleaning and preprocessing
│   │   ├── clean_text()
│   │   ├── remove_html_tags()
│   │   └── normalize_date()
│   │
│   ├── cache_manager.py       # Caching utilities
│   │   ├── cache_articles()
│   │   ├── get_cached_data()
│   │   └── clear_cache()
│   │
│   ├── formatters.py          # Data formatting functions
│   │   ├── format_date()
│   │   ├── format_source()
│   │   └── truncate_text()
│   │
│   ├── validators.py          # Input validation
│   │   ├── validate_api_key()
│   │   ├── validate_url()
│   │   └── validate_date_range()
│   │
│   └── logger.py              # Logging configuration
│       └── setup_logger()
│
├── styles/                     # CSS stylesheets
│   ├── main.css               # Main stylesheet
│   ├── dark_theme.css         # Dark mode styles
│   └── mobile.css             # Mobile responsive styles
│
├── data/                       # Data storage (gitignored)
│   ├── cache/                 # Cached articles
│   ├── bookmarks/             # Saved bookmarks
│   └── logs/                  # Application logs
│
├── tests/                      # Unit tests
│   ├── __init__.py
│   ├── test_news_fetcher.py
│   ├── test_summarizer.py
│   ├── test_analyzer.py
│   └── test_utils.py
│
└── docs/                       # Documentation
    ├── API.md                 # API documentation
    ├── CONTRIBUTING.md        # Contribution guidelines
    ├── DEPLOYMENT.md          # Deployment guide
    └── CHANGELOG.md           # Version history
```

---

## 🔌 API Integration

### API Integration Architecture

```mermaid
graph TB
    subgraph "Application Core"
        A[News Aggregator Core]
    end
    
    subgraph "API Management Layer"
        B[API Gateway]
        C[Rate Limiter]
        D[Request Queue]
        E[Circuit Breaker]
    end
    
    subgraph "NewsAPI Integration"
        F[NewsAPI Client]
        G[Endpoint Manager]
        H[Response Parser]
    end
    
    subgraph "RSS Integration"
        I[RSS Feed Reader]
        J[Feed Parser]
        K[XML Processor]
    end
    
    subgraph "Other APIs"
        L[Google News Client]
        M[Reddit API Client]
        N[Twitter API Client]
    end
    
    subgraph "External Services"
        O[NewsAPI.org]
        P[RSS Feeds]
        Q[Google News]
        R[Reddit]
        S[Twitter]
    end
    
    A --> B
    B --> C
    C --> D
    D --> E
    
    E --> F
    E --> I
    E --> L
    E --> M
    E --> N
    
    F --> G
    G --> H
    H --> O
    
    I --> J
    J --> K
    K --> P
    
    L --> Q
    M --> R
    N --> S
    
    H --> T[Response Cache]
    K --> T
    
    T --> A
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#F5A623,stroke:#333,stroke-width:2px
    style E fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style T fill:#50E3C2,stroke:#333,stroke-width:2px
    style O fill:#7ED321,stroke:#333,stroke-width:2px
    style P fill:#7ED321,stroke:#333,stroke-width:2px
    style Q fill:#7ED321,stroke:#333,stroke-width:2px
```

### Data Processing Pipeline

```mermaid
flowchart LR
    subgraph "Input Stage"
        A1[Raw Article Data]
        A2[API Response]
        A3[RSS Feed]
    end
    
    subgraph "Validation"
        B1[Schema Validation]
        B2[Data Type Check]
        B3[Required Fields]
    end
    
    subgraph "Cleaning"
        C1[Remove HTML Tags]
        C2[Normalize Text]
        C3[Remove Duplicates]
        C4[Fix Encoding]
    end
    
    subgraph "Enrichment"
        D1[Extract Images]
        D2[Parse Metadata]
        D3[Detect Language]
        D4[Calculate Reading Time]
    end
    
    subgraph "NLP Processing"
        E1[Tokenization]
        E2[Named Entity Recognition]
        E3[Keyword Extraction]
        E4[Topic Modeling]
    end
    
    subgraph "Analysis"
        F1[Sentiment Analysis]
        F2[Category Classification]
        F3[Quality Score]
        F4[Relevance Score]
    end
    
    subgraph "Output Stage"
        G1[Formatted Article]
        G2[Store in Cache]
        G3[Index for Search]
        G4[Update Database]
    end
    
    A1 --> B1
    A2 --> B1
    A3 --> B1
    
    B1 --> B2
    B2 --> B3
    
    B3 --> C1
    C1 --> C2
    C2 --> C3
    C3 --> C4
    
    C4 --> D1
    D1 --> D2
    D2 --> D3
    D3 --> D4
    
    D4 --> E1
    E1 --> E2
    E2 --> E3
    E3 --> E4
    
    E4 --> F1
    F1 --> F2
    F2 --> F3
    F3 --> F4
    
    F4 --> G1
    G1 --> G2
    G2 --> G3
    G3 --> G4
    
    style B1 fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style C1 fill:#F5A623,stroke:#333,stroke-width:2px
    style E1 fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style F1 fill:#50E3C2,stroke:#333,stroke-width:2px
    style G1 fill:#7ED321,stroke:#333,stroke-width:2px
```

### NewsAPI Integration

```python
import requests
from config import NEWS_API_KEY, NEWS_API_ENDPOINT

def fetch_ai_news(query='artificial intelligence', page_size=20):
    """
    Fetch AI-related news from NewsAPI
    
    Args:
        query (str): Search query
        page_size (int): Number of articles to fetch
    
    Returns:
        list: List of article dictionaries
    """
    params = {
        'q': query,
        'apiKey': NEWS_API_KEY,
        'pageSize': page_size,
        'language': 'en',
        'sortBy': 'publishedAt'
    }
    
    response = requests.get(NEWS_API_ENDPOINT, params=params)
    
    if response.status_code == 200:
        data = response.json()
        return data.get('articles', [])
    else:
        print(f"Error: {response.status_code}")
        return []
```

### RSS Feed Integration

```python
import feedparser

def fetch_from_rss(feed_url):
    """
    Parse RSS feed and extract articles
    
    Args:
        feed_url (str): URL of the RSS feed
    
    Returns:
        list: List of article dictionaries
    """
    feed = feedparser.parse(feed_url)
    articles = []
    
    for entry in feed.entries[:10]:  # Get top 10
        article = {
            'title': entry.title,
            'description': entry.get('summary', ''),
            'url': entry.link,
            'publishedAt': entry.get('published', ''),
            'source': {'name': feed.feed.title}
        }
        articles.append(article)
    
    return articles
```

### Supported News Sources

| Source | Type | Coverage | API/RSS |
|--------|------|----------|---------|
| **TechCrunch** | Tech News | AI, Startups | NewsAPI |
| **The Verge** | Tech News | AI, Technology | NewsAPI |
| **Wired** | Technology | AI, Science | RSS |
| **MIT Technology Review** | Research | AI Research | RSS |
| **VentureBeat AI** | Industry | AI Business | RSS |
| **Ars Technica** | Technology | AI Tech | NewsAPI |
| **ArXiv AI** | Research Papers | Academic | RSS |
| **Google AI Blog** | Company Blog | AI Updates | RSS |
| **OpenAI Blog** | Company Blog | AI Research | RSS |
| **DeepMind** | Company Blog | AI Research | RSS |

---

## 🎨 Customization

### Custom Themes

Create a custom theme in `styles/custom_theme.css`:

```css
/* Custom Color Scheme */
:root {
    --primary-color: #4A90E2;
    --secondary-color: #50E3C2;
    --background-color: #F8F9FA;
    --text-color: #333333;
    --card-background: #FFFFFF;
    --border-color: #E1E4E8;
}

/* Dark Mode */
[data-theme="dark"] {
    --primary-color: #5DADE2;
    --background-color: #1E1E1E;
    --text-color: #E0E0E0;
    --card-background: #2D2D2D;
    --border-color: #404040;
}

/* Card Styles */
.article-card {
    background: var(--card-background);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 20px;
    margin: 15px 0;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.article-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
}
```

### Adding New News Sources

1. **Add source to `config.py`:**

```python
NEW_SOURCES = {
    'custom-ai-blog': {
        'name': 'Custom AI Blog',
        'type': 'rss',
        'url': 'https://example.com/feed.xml',
        'category': 'Industry'
    }
}
```

2. **Update `services/news_fetcher.py`:**

```python
def fetch_custom_source(source_config):
    if source_config['type'] == 'rss':
        return fetch_from_rss(source_config['url'])
    elif source_config['type'] == 'api':
        return fetch_from_api(source_config)
```

### Custom Filters

Add custom filters in `ui/sidebar.py`:

```python
def create_custom_filter():
    st.sidebar.subheader("Advanced Filters")
    
    # Sentiment filter
    sentiment = st.sidebar.multiselect(
        "Sentiment",
        ["Positive", "Neutral", "Negative"]
    )
    
    # Reading time filter
    reading_time = st.sidebar.slider(
        "Max Reading Time (min)",
        min_value=1,
        max_value=20,
        value=10
    )
    
    return {'sentiment': sentiment, 'reading_time': reading_time}
```

---

## 🎯 Features in Detail

### 1. Article Summarization

Uses NLP techniques to generate concise summaries:

```python
from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_article(text, max_length=150):
    """Generate article summary"""
    summary = summarizer(text, max_length=max_length, min_length=50)
    return summary[0]['summary_text']
```

### 2. Sentiment Analysis

Analyze article sentiment:

```python
from textblob import TextBlob

def analyze_sentiment(text):
    """Analyze sentiment of article"""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"
```

### 3. Topic Clustering

Group similar articles:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def cluster_articles(articles, n_clusters=5):
    """Cluster articles by topic"""
    texts = [a['title'] + ' ' + a['description'] for a in articles]
    
    vectorizer = TfidfVectorizer(max_features=100)
    X = vectorizer.fit_transform(texts)
    
    kmeans = KMeans(n_clusters=n_clusters)
    clusters = kmeans.fit_predict(X)
    
    return clusters
```

### 4. Bookmark System

Save articles for later:

```python
import json
import os

def save_bookmark(article):
    """Save article to bookmarks"""
    bookmarks_file = 'data/bookmarks/bookmarks.json'
    
    # Load existing bookmarks
    if os.path.exists(bookmarks_file):
        with open(bookmarks_file, 'r') as f:
            bookmarks = json.load(f)
    else:
        bookmarks = []
    
    # Add new bookmark
    bookmarks.append({
        'title': article['title'],
        'url': article['url'],
        'saved_at': datetime.now().isoformat()
    })
    
    # Save back to file
    with open(bookmarks_file, 'w') as f:
        json.dump(bookmarks, f, indent=2)
```

---

## ⚡ Performance

### Optimization Techniques

1. **Caching**: Streamlit's `@st.cache_data` decorator caches API responses
2. **Lazy Loading**: Load images and content on demand
3. **Pagination**: Display limited articles per page
4. **Async Requests**: Parallel API calls for faster loading
5. **Data Compression**: Compress cached data to save space

### Performance Metrics

| Metric | Value |
|--------|-------|
| **Initial Load Time** | < 2 seconds |
| **Article Fetch Time** | < 1 second (cached) |
| **Article Fetch Time** | < 3 seconds (fresh) |
| **Memory Usage** | ~150 MB |
| **API Calls/Hour** | ~100 (within free tier limits) |

### Database Schema

```mermaid
erDiagram
    ARTICLE ||--o{ BOOKMARK : saved_in
    ARTICLE ||--o{ COMMENT : has
    ARTICLE }o--|| SOURCE : from
    ARTICLE }o--o{ CATEGORY : belongs_to
    ARTICLE }o--o{ TAG : tagged_with
    USER ||--o{ BOOKMARK : creates
    USER ||--o{ COMMENT : writes
    USER ||--o{ PREFERENCE : has
    
    ARTICLE {
        string id PK
        string title
        text content
        text summary
        string url
        string image_url
        datetime published_at
        datetime fetched_at
        string source_id FK
        float sentiment_score
        int reading_time
        string language
        json metadata
    }
    
    SOURCE {
        string id PK
        string name
        string url
        string type
        boolean active
        datetime last_fetched
    }
    
    CATEGORY {
        string id PK
        string name
        string slug
        string description
    }
    
    TAG {
        string id PK
        string name
        int frequency
    }
    
    USER {
        string id PK
        string email
        string username
        datetime created_at
        json preferences
    }
    
    BOOKMARK {
        string id PK
        string user_id FK
        string article_id FK
        datetime created_at
        text notes
    }
    
    COMMENT {
        string id PK
        string user_id FK
        string article_id FK
        text content
        datetime created_at
    }
    
    PREFERENCE {
        string id PK
        string user_id FK
        json sources
        json categories
        json keywords
    }
```

### Data Model Relationships

```mermaid
graph TB
    subgraph "Core Entities"
        A[Article]
        B[Source]
        C[Category]
    end
    
    subgraph "User Entities"
        D[User]
        E[Bookmark]
        F[Preference]
    end
    
    subgraph "Metadata"
        G[Tag]
        H[Comment]
        I[Analytics]
    end
    
    B -->|publishes| A
    C -->|classifies| A
    A -->|tagged_with| G
    
    D -->|saves| E
    E -->|references| A
    D -->|sets| F
    F -->|filters| B
    F -->|filters| C
    
    D -->|writes| H
    H -->|on| A
    A -->|tracked_in| I
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#F5A623,stroke:#333,stroke-width:2px
    style I fill:#7ED321,stroke:#333,stroke-width:2px
```

### Caching Strategy

```python
import streamlit as st
from datetime import datetime, timedelta

@st.cache_data(ttl=300)  # Cache for 5 minutes
def fetch_news_cached(query, page_size):
    """Cached news fetching function"""
    return fetch_ai_news(query, page_size)

# Clear cache programmatically
if st.sidebar.button("Refresh News"):
    st.cache_data.clear()
    st.rerun()
```

### Cache Management Flow

```mermaid
flowchart TD
    A[User Request] --> B{Check Cache}
    B -->|Hit| C[Retrieve from Cache]
    B -->|Miss| D[Fetch from API]
    
    C --> E{Cache Valid?}
    E -->|Yes| F[Return Cached Data]
    E -->|No| G[Mark Stale]
    
    D --> H{API Success?}
    H -->|Yes| I[Process Response]
    H -->|No| J{Fallback Available?}
    
    J -->|Yes| K[Use Cached Data]
    J -->|No| L[Show Error]
    
    I --> M[Update Cache]
    M --> N[Set TTL]
    N --> F
    
    G --> D
    K --> F
    
    F --> O[Display to User]
    L --> P[Error Handler]
    
    style B fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#50E3C2,stroke:#333,stroke-width:2px
    style D fill:#F5A623,stroke:#333,stroke-width:2px
    style M fill:#7ED321,stroke:#333,stroke-width:2px
    style L fill:#FF6B6B,stroke:#333,stroke-width:2px,color:#fff
```

### Error Handling Strategy

```mermaid
flowchart TD
    A[API Request] --> B{Request Type}
    B -->|Critical| C[Synchronous Call]
    B -->|Non-Critical| D[Async Call]
    
    C --> E{Success?}
    D --> E
    
    E -->|Yes| F[Process Response]
    E -->|No| G{Error Type}
    
    G -->|Network Error| H[Retry Logic]
    G -->|API Limit| I[Use Cache]
    G -->|Invalid Data| J[Log & Skip]
    G -->|Timeout| K[Fallback Source]
    
    H --> L{Retry Count}
    L -->|< Max| M[Wait & Retry]
    L -->|>= Max| N[Use Fallback]
    
    M --> E
    
    I --> O[Return Cached]
    J --> P[Continue Processing]
    K --> Q[Alternative API]
    N --> O
    
    Q --> E
    
    O --> R[Deliver to User]
    P --> R
    F --> R
    
    R --> S{User Notification}
    S -->|Error Occurred| T[Show Warning]
    S -->|Partial Data| U[Show Info]
    S -->|Success| V[No Notification]
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#F5A623,stroke:#333,stroke-width:2px
    style G fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style R fill:#7ED321,stroke:#333,stroke-width:2px
    style T fill:#FF6B6B,stroke:#333,stroke-width:2px,color:#fff
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. API Key Not Working

**Problem**: `401 Unauthorized` error

**Solution**:
```bash
# Verify API key is set correctly
echo $NEWS_API_KEY

# Check .env file
cat .env | grep NEWS_API_KEY

# Test API key manually
curl "https://newsapi.org/v2/everything?q=ai&apiKey=YOUR_API_KEY"
```

#### 2. No Articles Displayed

**Problem**: Empty results or loading forever

**Solution**:
- Check internet connection
- Verify API key has not exceeded rate limits
- Check console for error messages
- Try clearing cache: `st.cache_data.clear()`

#### 3. Slow Loading

**Problem**: Application loads slowly

**Solution**:
- Reduce `ARTICLES_PER_PAGE` in config
- Enable caching
- Check API response time
- Consider using a VPN if API is geoblocked

#### 4. Import Errors

**Problem**: `ModuleNotFoundError`

**Solution**:
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Or install specific package
pip install streamlit requests feedparser
```

#### 5. CSS Not Loading

**Problem**: Styles not applied

**Solution**:
- Check CSS file path in `app.py`
- Verify CSS syntax
- Clear browser cache
- Restart Streamlit server

### Debug Mode

Enable debug mode for detailed error messages:

```python
# In app.py
import streamlit as st

st.set_page_config(
    page_title="AI News Aggregator",
    page_icon="🤖",
    layout="wide"
)

# Enable debug mode
DEBUG = True

if DEBUG:
    st.sidebar.write("Debug Info:")
    st.sidebar.write(f"API Key: {'Set' if NEWS_API_KEY else 'Not Set'}")
    st.sidebar.write(f"Cache Status: {st.cache_data.clear.__doc__}")
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Contribution Workflow

```mermaid
gitGraph
    commit id: "Initial Release"
    branch develop
    checkout develop
    commit id: "Setup dev environment"
    
    branch feature/new-source
    checkout feature/new-source
    commit id: "Add Reddit API"
    commit id: "Add tests"
    commit id: "Update docs"
    
    checkout develop
    merge feature/new-source
    
    branch feature/ui-improvement
    checkout feature/ui-improvement
    commit id: "Redesign cards"
    commit id: "Add animations"
    
    checkout develop
    merge feature/ui-improvement
    
    branch bugfix/cache-issue
    checkout bugfix/cache-issue
    commit id: "Fix cache bug"
    
    checkout develop
    merge bugfix/cache-issue
    commit id: "Prepare release"
    
    checkout main
    merge develop tag: "v2.0.0"
    
    checkout develop
    commit id: "Start v2.1 development"
```

### Pull Request Flow

```mermaid
flowchart TD
    A[Fork Repository] --> B[Clone to Local]
    B --> C[Create Feature Branch]
    C --> D[Make Changes]
    D --> E[Write Tests]
    E --> F{Tests Pass?}
    
    F -->|No| G[Fix Issues]
    G --> D
    
    F -->|Yes| H[Commit Changes]
    H --> I[Push to Fork]
    I --> J[Create PR]
    
    J --> K{Review Process}
    K -->|Changes Requested| L[Address Feedback]
    L --> D
    
    K -->|Approved| M[Merge to Main]
    M --> N[Deploy to Production]
    N --> O[Close PR]
    
    O --> P[Celebrate! 🎉]
    
    style A fill:#4A90E2,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#F5A623,stroke:#333,stroke-width:2px
    style K fill:#BD10E0,stroke:#333,stroke-width:2px,color:#fff
    style M fill:#7ED321,stroke:#333,stroke-width:2px
    style P fill:#FFD93D,stroke:#333,stroke-width:2px
```

### Code Review Process

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> ReadyForReview: Mark Ready
    
    ReadyForReview --> InReview: Reviewer Assigned
    InReview --> ChangesRequested: Issues Found
    InReview --> Approved: LGTM
    
    ChangesRequested --> InProgress: Author Updates
    InProgress --> ReadyForReview: Updates Complete
    
    Approved --> Testing: Run CI/CD
    Testing --> Failed: Tests Fail
    Testing --> Passed: Tests Pass
    
    Failed --> InProgress: Fix Issues
    Passed --> Merged: Merge to Main
    
    Merged --> [*]
    
    note right of InReview
        - Code quality check
        - Documentation review
        - Test coverage check
        - Security scan
    end note
```

### How to Contribute

1. **Fork the Repository**
   ```bash
   git fork https://github.com/ali-mir-07/AI-News-Aggregator.git
   ```

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

3. **Make Your Changes**
   - Write clean, documented code
   - Follow PEP 8 style guide
   - Add tests for new features
   - Update documentation

4. **Commit Your Changes**
   ```bash
   git commit -m "Add: Amazing new feature"
   ```

5. **Push to Your Fork**
   ```bash
   git push origin feature/amazing-feature
   ```

6. **Open a Pull Request**
   - Provide clear description of changes
   - Reference any related issues
   - Wait for review and address feedback

### Contribution Guidelines

- **Code Style**: Follow PEP 8 Python style guide
- **Documentation**: Update README and docstrings
- **Testing**: Add unit tests for new features
- **Commit Messages**: Use clear, descriptive messages
  - `Add:` for new features
  - `Fix:` for bug fixes
  - `Update:` for changes to existing features
  - `Refactor:` for code restructuring
  - `Docs:` for documentation updates

### Areas for Contribution

- 🌐 Add new news sources
- 🎨 Improve UI/UX design
- 🧠 Enhance NLP features
- 📊 Add data visualization
- 🌍 Multi-language support
- 📱 Mobile app development
- 🔧 Performance optimization
- 📖 Documentation improvements

---

## 🗺️ Future Roadmap

### Development Timeline

```mermaid
gantt
    title AI News Aggregator Roadmap
    dateFormat YYYY-MM-DD
    section Version 2.0
    Advanced AI Summarization    :2026-04-01, 30d
    Voice Reading Feature        :2026-04-15, 25d
    Personalized Feed ML         :2026-05-01, 40d
    Social Features              :2026-05-20, 30d
    Browser Extension            :2026-06-01, 25d
    Mobile Apps (iOS/Android)    :2026-06-15, 45d
    
    section Version 2.5
    Multi-language Support       :2026-07-01, 35d
    Collaborative Bookmarks      :2026-07-20, 20d
    Newsletter Integration       :2026-08-01, 25d
    Offline Mode                 :2026-08-15, 30d
    Custom RSS Feeds             :2026-09-01, 20d
    Developer API                :2026-09-15, 25d
    
    section Version 3.0
    AI Chat Assistant            :2026-10-01, 40d
    Research Tools               :2026-10-20, 35d
    Audio Podcasts               :2026-11-01, 30d
    AR/VR Integration           :2026-11-15, 45d
    Blockchain Verification      :2026-12-01, 40d
    Enterprise Features          :2026-12-20, 40d
```

### Feature Priority Matrix

```mermaid
quadrantChart
    title Feature Priority Matrix
    x-axis Low Effort --> High Effort
    y-axis Low Impact --> High Impact
    quadrant-1 Plan Carefully
    quadrant-2 Do First
    quadrant-3 Do Later
    quadrant-4 Quick Wins
    
    Advanced AI Summarization: [0.7, 0.9]
    Voice Reading: [0.5, 0.7]
    Personalized Feed: [0.8, 0.95]
    Social Features: [0.6, 0.65]
    Browser Extension: [0.4, 0.75]
    Mobile Apps: [0.85, 0.9]
    Multi-language: [0.6, 0.8]
    Newsletter: [0.3, 0.6]
    Offline Mode: [0.5, 0.5]
    Custom RSS: [0.3, 0.4]
    Developer API: [0.7, 0.7]
    AI Chat: [0.75, 0.85]
```

### Version 2.0 (Q2 2026)

- [ ] **Advanced AI Summarization** using GPT-4 or Claude
- [ ] **Voice Reading** - Text-to-speech for articles
- [ ] **Personalized Feed** - ML-based recommendation engine
- [ ] **Social Features** - Share and discuss articles
- [ ] **Browser Extension** - Quick access from any page
- [ ] **Mobile Apps** - iOS and Android native apps

### Version 2.5 (Q3 2026)

- [ ] **Multi-language Support** - 10+ languages
- [ ] **Collaborative Bookmarks** - Share reading lists
- [ ] **Newsletter Integration** - Daily/weekly email digests
- [ ] **Offline Mode** - Read cached articles offline
- [ ] **Custom RSS Feeds** - Create personalized feeds
- [ ] **API Access** - Developer API for integration

### Version 3.0 (Q4 2026)

- [ ] **AI Chat Assistant** - Ask questions about articles
- [ ] **Research Tools** - Citation management, notes
- [ ] **Audio Podcasts** - Convert articles to podcasts
- [ ] **AR/VR Integration** - Immersive news reading
- [ ] **Blockchain Verification** - Verify news authenticity
- [ ] **Enterprise Features** - Team dashboards, analytics

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 Ali Mir

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

### Open Source Libraries

- **Streamlit** - Making Python web apps simple and beautiful
- **NewsAPI** - Comprehensive news aggregation service
- **Requests** - Elegant HTTP library for Python
- **Pandas** - Powerful data analysis toolkit
- **NLTK/spaCy** - Natural language processing libraries
- **Beautiful Soup** - Web scraping made easy

### Data Sources

- NewsAPI.org - Primary news aggregation
- Various RSS feeds from tech publications
- Reddit API - Community discussions
- ArXiv - Research papers

### Inspiration

- Stay up-to-date with the rapidly evolving AI landscape
- Centralize information from multiple sources
- Make news consumption more efficient
- Open-source community contributions

### Contributors

Special thanks to all contributors who have helped improve this project!

[View Contributors](https://github.com/ali-mir-07/AI-News-Aggregator/graphs/contributors)

---

## 📞 Support & Contact

### Get Help

- **Issues**: [GitHub Issues](https://github.com/ali-mir-07/AI-News-Aggregator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/ali-mir-07/AI-News-Aggregator/discussions)
- **Email**: [Your Email] (for private inquiries)
- **Documentation**: [Wiki](https://github.com/ali-mir-07/AI-News-Aggregator/wiki)

### Stay Updated

- ⭐ **Star** the repository to show support
- 👁️ **Watch** for updates and new releases
- 🍴 **Fork** to create your own version
- 📢 **Share** with others who might find it useful

---

## 📊 Project Statistics

![GitHub stars](https://img.shields.io/github/stars/ali-mir-07/AI-News-Aggregator?style=social)
![GitHub forks](https://img.shields.io/github/forks/ali-mir-07/AI-News-Aggregator?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/ali-mir-07/AI-News-Aggregator?style=social)
![GitHub issues](https://img.shields.io/github/issues/ali-mir-07/AI-News-Aggregator)
![GitHub pull requests](https://img.shields.io/github/issues-pr/ali-mir-07/AI-News-Aggregator)
![GitHub last commit](https://img.shields.io/github/last-commit/ali-mir-07/AI-News-Aggregator)
![GitHub code size](https://img.shields.io/github/languages/code-size/ali-mir-07/AI-News-Aggregator)

---

## 🌟 Stargazers

If you find this project useful, please consider giving it a star! ⭐

[![Stargazers repo roster for @ali-mir-07/AI-News-Aggregator](https://reporoster.com/stars/ali-mir-07/AI-News-Aggregator)](https://github.com/ali-mir-07/AI-News-Aggregator/stargazers)

---

## 📝 Citation

If you use this project in your research or work, please cite:

```bibtex
@software{ai_news_aggregator_2024,
  author = {Ali Mir},
  title = {AI News Aggregator: Intelligent News Curation Platform},
  year = {2024},
  url = {https://github.com/ali-mir-07/AI-News-Aggregator},
  version = {1.0.0},
  note = {Python-based news aggregation platform with AI-powered features}
}
```

---

<div align="center">

**Built with ❤️ for the AI Community**

[Report Bug](https://github.com/ali-mir-07/AI-News-Aggregator/issues) • [Request Feature](https://github.com/ali-mir-07/AI-News-Aggregator/issues) • [Documentation](https://github.com/ali-mir-07/AI-News-Aggregator/wiki)

---

⭐ **Don't forget to star the repository if you found it helpful!** ⭐

</div>
