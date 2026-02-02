from typing import List, Dict, Any

def FormatDailyDocument(entries: List[Dict[str, Any]]) -> str:
    """
    Formats the daily posts into a Discord-friendly message.
    
    Args:
        entries (List[Dict]): List of post entries.
        
    Returns:
        str: Formatted message string.
    """
    lines = [
        "🗞️ **DAILY TECH DIGEST**",
        "_Tổng hợp tin công nghệ hôm nay_\n"
    ]

    for i, e in enumerate(entries, 1):
        lines.append(
            f"""### {i}. {e['title']}
🔗 {e['link']}
🧠 {e['summary']}
"""
        )

    # Discord has a 2000 char limit. Truncate if necessary.
    # Ideally, we should split into multiple messages, but for now simple truncation.
    return "\n".join(lines)[:1900]
