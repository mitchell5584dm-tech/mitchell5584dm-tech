"""Local-only LLM assistant scaffold for Arcana-Forensics.

Design: docs/HYBRID_LLM_DESIGN.md. Standard library only. The model is an
analyst aid: it never writes evidence, and every claim must cite evidence.
"""

BANNER = "AI-assisted draft - requires examiner review"
