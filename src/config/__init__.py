"""Configuration utilities for language-specific generation."""

from .language_profiles import LANGUAGE_PROFILES, LanguageProfile, get_language_profile, SUPPORTED_LANGUAGES

__all__ = [
    "LANGUAGE_PROFILES",
    "LanguageProfile",
    "get_language_profile",
    "SUPPORTED_LANGUAGES",
]
