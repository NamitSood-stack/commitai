"""
commitai - AI-powered git commit message generator using Google Gemini
"""

__version__ = "1.0.0"
__author__ = "Namit Sood"
__license__ = "MIT"

from .gemini import generate_commit_message

__all__ = ["generate_commit_message"]