"""
Helper utilities for News Big Data Search Engine.
Provides text snippet extraction, date formatting, and dark neon Plotly styling presets.
"""

import re
from datetime import datetime


PREDEFINED_SEARCHES = [
    "artificial intelligence",
    "climate change",
    "cricket",
    "technology",
    "elections",
    "business"
]

COLOR_PALETTE = [
    "#00F5FF", "#7C3AED", "#22D3EE", "#A78BFA",
    "#38BDF8", "#EC4899", "#F59E0B", "#10B981",
    "#6366F1", "#8B5CF6"
]


def extract_snippet(content: str, query: str, max_chars: int = 240) -> str:
    """
    Extracts a relevant contextual text snippet surrounding query terms.
    Highlights matching keywords using standard HTML mark tags with dark neon glow.
    """
    if not content:
        return ""

    if not query or query.strip() == "":
        snippet = content[:max_chars] + ("..." if len(content) > max_chars else "")
        return snippet

    # Split query into keywords
    keywords = [re.escape(k.strip()) for k in query.split() if len(k.strip()) > 2]

    if not keywords:
        snippet = content[:max_chars] + ("..." if len(content) > max_chars else "")
        return snippet

    # Search for first occurrence of any keyword
    regex_pattern = re.compile(r"|".join(keywords), re.IGNORECASE)
    match = regex_pattern.search(content)

    if match:
        start_pos = max(0, match.start() - 60)
        end_pos = min(len(content), match.end() + 180)

        snippet = content[start_pos:end_pos]
        if start_pos > 0:
            snippet = "..." + snippet
        if end_pos < len(content):
            snippet = snippet + "..."
    else:
        snippet = content[:max_chars] + ("..." if len(content) > max_chars else "")

    # Highlight keywords with neon cyan glow
    for kw in keywords:
        snippet = re.sub(
            f"({kw})",
            r"<mark style='background-color: rgba(0, 245, 255, 0.25); color: #00F5FF; border: 1px solid #00F5FF; padding: 2px 5px; border-radius: 4px; font-weight: 700;'>\1</mark>",
            snippet,
            flags=re.IGNORECASE
        )

    return snippet


def format_number(val: int) -> str:
    """Formats integers with comma separators."""
    return f"{val:,}" if isinstance(val, (int, float)) else str(val)


def format_datetime(dt_val) -> str:
    """Formats datetime objects or strings into clean human-readable date."""
    if isinstance(dt_val, datetime):
        return dt_val.strftime("%b %d, %Y (%H:%M)")
    elif isinstance(dt_val, str):
        try:
            dt = datetime.fromisoformat(dt_val.replace("Z", "+00:00"))
            return dt.strftime("%b %d, %Y (%H:%M)")
        except Exception:
            return dt_val
    return str(dt_val)


def apply_plotly_theme(fig, title: str = "", x_label: str = "", y_label: str = ""):
    """Applies a clean, dark neon layout theme to Plotly figures."""
    fig.update_layout(
        title=dict(text=f"<b>{title}</b>", font=dict(size=15, family="Inter, sans-serif", color="#F8FAFC")),
        xaxis=dict(
            title=dict(text=x_label, font=dict(color="#94A3B8")),
            showgrid=True, gridcolor="#1E293B", zerolinecolor="#1E293B",
            tickfont=dict(color="#94A3B8")
        ),
        yaxis=dict(
            title=dict(text=y_label, font=dict(color="#94A3B8")),
            showgrid=True, gridcolor="#1E293B", zerolinecolor="#1E293B",
            tickfont=dict(color="#94A3B8")
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=30, r=30, t=30, b=30),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
            font=dict(color="#E2E8F0")
        ),
        font=dict(family="Inter, sans-serif", color="#F8FAFC")
    )
    return fig
