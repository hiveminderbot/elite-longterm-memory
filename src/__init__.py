"""Elite Longterm Memory - Ultimate AI agent memory system.

Combines 6 proven approaches into one bulletproof architecture:
- HOT RAM: SESSION-STATE.md for active working memory
- WARM STORE: LanceDB vectors for semantic search
- COLD STORE: Git-Notes knowledge graph for permanent decisions
- CURATED ARCHIVE: MEMORY.md + daily/ for human-readable memory
- CLOUD BACKUP: SuperMemory for cross-device sync
- AUTO-EXTRACTION: Mem0 for automatic fact extraction
"""

__version__ = "1.2.3"
__author__ = "NextFrontierBuilds"

from .memory_store import MemoryStore
from .retrieval import MemoryRetriever
from .embedding import EmbeddingManager

__all__ = ["MemoryStore", "MemoryRetriever", "EmbeddingManager"]
