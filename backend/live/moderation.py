"""Rate limiting and basic content sanitization for live Q&A chat."""

import re
import time
from collections import deque
from typing import Deque, Dict

URL_PATTERN = re.compile(r"https?://\S+", re.IGNORECASE)
WHITESPACE_PATTERN = re.compile(r"\s+")
