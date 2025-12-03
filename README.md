# Hot Hub - Unified Hot Content Aggregator

A unified platform for gathering trending content from:
- **GitHub** - Trending repositories
- **Toutiao** - Hot searches
- **Weibo** - Hot searches and topics
- **Zhihu** - Hot searches, questions, and videos
- **Douyin** - Hot searches, stars, lives, music, and brands

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run all platforms:

```bash
python main.py
```

## Output

Results are stored in platform-specific directories:

```
outputs/
├── github/
│   ├── README.md
│   └── archives/
├── toutiao/
│   ├── README.md
│   ├── archives/
│   └── raw/
├── weibo/
│   ├── README.md
│   ├── archives/
│   └── raw/
├── zhihu/
│   ├── README.md
│   ├── archives/
│   └── raw/
└── douyin/
    ├── README.md
    ├── archives/
    └── raw/
```

## Structure

```
hot-hub/
├── main.py              # Unified entry point
├── platforms/           # Platform-specific clients
│   ├── github.py
│   ├── toutiao.py
│   ├── weibo.py
│   ├── zhihu.py
│   └── douyin.py
├── utils/               # Shared utilities
│   ├── files.py         # File operations
│   └── network.py       # HTTP utilities
├── templates/           # Markdown templates
└── outputs/             # Platform-specific outputs
```

## Features

- **Unified execution**: Run all platforms with a single command
- **Error handling**: Failures in one platform don't affect others
- **Separate outputs**: Each platform stores results in its own directory
- **Shared utilities**: Avoid code duplication with common utilities
