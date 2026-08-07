"""Utility functions for data analytics calculations and transformations."""

import math
import re
from datetime import datetime, date
from typing import List, Dict, Any, Union, Optional


def safe_divide(numerator: Union[int, float], denominator: Union[int, float], default: float = 0.0) -> float:
    """Safely divides two numbers, avoiding DivisionByZero errors."""
    if not denominator or denominator == 0:
        return float(default)
    return float(numerator) / float(denominator)


def calculate_percentage(part: Union[int, float], total: Union[int, float], precision: int = 2) -> float:
    """Calculates percentage of part over total."""
    if total <= 0:
        return 0.0
    return round((float(part) / float(total)) * 100.0, precision)


def calculate_growth_rate(current: Union[int, float], previous: Union[int, float], precision: int = 2) -> float:
    """Calculates percentage growth rate from previous to current value."""
    if previous == 0:
        if current > 0:
            return 100.0
        return 0.0
    growth = ((float(current) - float(previous)) / float(previous)) * 100.0
    return round(growth, precision)


def calculate_mean(values: List[Union[int, float]]) -> float:
    """Calculates arithmetic mean of a list of numbers."""
    if not values:
        return 0.0
    return sum(values) / len(values)


def calculate_median(values: List[Union[int, float]]) -> float:
    """Calculates median of a list of numbers."""
    if not values:
        return 0.0
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2.0
    return float(sorted_vals[mid])


def calculate_std_dev(values: List[Union[int, float]]) -> float:
    """Calculates sample standard deviation."""
    if len(values) < 2:
        return 0.0
    mean = calculate_mean(values)
    variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    return round(math.sqrt(variance), 4)


def format_number(val: Union[int, float], precision: int = 2) -> str:
    """Formats number with human-readable suffix (K, M, B)."""
    if val is None:
        return "0"
    num = float(val)
    abs_num = abs(num)
    if abs_num >= 1_000_000_000:
        return f"{num / 1_000_000_000:.{precision}f}B"
    elif abs_num >= 1_000_000:
        return f"{num / 1_000_000:.{precision}f}M"
    elif abs_num >= 1_000:
        return f"{num / 1_000:.{precision}f}K"
    elif isinstance(val, int) or num.is_integer():
        return f"{int(num):,}"
    return f"{num:.{precision}f}"


def parse_date(date_input: Any) -> Optional[datetime]:
    """Parses various date representations into datetime object."""
    if isinstance(date_input, datetime):
        return date_input
    if isinstance(date_input, date):
        return datetime.combine(date_input, datetime.min.time())
    if isinstance(date_input, str):
        formats = [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d",
            "%d/%m/%Y",
            "%m/%d/%Y",
        ]
        for fmt in formats:
            try:
                return datetime.strptime(date_input.strip(), fmt)
            except ValueError:
                continue
    return None


def analyze_sentiment(text: str) -> str:
    """Classifies sentiment of text into 'positive', 'negative', or 'neutral' based on keyword lexicon."""
    if not text:
        return "neutral"
    
    pos_words = {
        "love", "loved", "great", "excellent", "masterpiece", "amazing", "fantastic",
        "brilliant", "wonderful", "best", "good", "enjoyed", "perfect", "stunning",
        "awesome", "incredible", "favorite", "superb", "top", "unforgettable"
    }
    neg_words = {
        "bad", "terrible", "horrible", "awful", "worst", "waste", "boring",
        "disappointed", "disappointing", "poor", "hate", "hated", "flawed",
        "dull", "lame", "annoying", "overrated", "unwatchable", "fail"
    }
    
    words = re.findall(r"\w+", text.lower())
    pos_count = sum(1 for w in words if w in pos_words)
    neg_count = sum(1 for w in words if w in neg_words)
    
    if pos_count > neg_count:
        return "positive"
    elif neg_count > pos_count:
        return "negative"
    return "neutral"
