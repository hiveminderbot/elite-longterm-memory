"""Embedding - Vector embedding management for semantic memory.

Handles:
- Text embedding generation
- Vector storage (LanceDB integration)
- Similarity search
"""

import os
import hashlib
from typing import List, Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class EmbeddedMemory:
    """A memory with its vector embedding."""
    id: str
    text: str
    embedding: List[float]
    metadata: Dict[str, Any]


class EmbeddingManager:
    """Manage vector embeddings for semantic memory search.
    
    This is a simplified implementation. In production, this would
    integrate with LanceDB and use OpenAI or local embedding models.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self._local_cache: Dict[str, EmbeddedMemory] = {}
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for text.
        
        In production, this would call OpenAI API or local model.
        For now, returns a simple hash-based mock embedding.
        
        Args:
            text: Text to embed
            
        Returns:
            Vector embedding (list of floats)
        """
        # Mock embedding for testing
        # In production, use:
        # - OpenAI: text-embedding-3-small
        # - Local: sentence-transformers/all-MiniLM-L6-v2
        
        hash_val = hashlib.md5(text.encode()).hexdigest()
        # Create a deterministic mock embedding
        embedding = [(int(hash_val[i:i+2], 16) / 255.0) for i in range(0, 32, 2)]
        return embedding
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts.
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of vector embeddings
        """
        return [self.embed_text(text) for text in texts]
    
    def calculate_similarity(self, emb1: List[float], emb2: List[float]) -> float:
        """Calculate cosine similarity between two embeddings.
        
        Args:
            emb1: First embedding
            emb2: Second embedding
            
        Returns:
            Similarity score (0-1)
        """
        if len(emb1) != len(emb2):
            return 0.0
        
        # Dot product
        dot_product = sum(a * b for a, b in zip(emb1, emb2))
        
        # Magnitudes
        mag1 = sum(a * a for a in emb1) ** 0.5
        mag2 = sum(b * b for b in emb2) ** 0.5
        
        if mag1 == 0 or mag2 == 0:
            return 0.0
        
        return dot_product / (mag1 * mag2)
    
    def store_memory(self, text: str, category: str = "general",
                     importance: float = 0.5, 
                     metadata: Optional[Dict[str, Any]] = None) -> str:
        """Store a memory with its embedding.
        
        Args:
            text: Memory text
            category: Memory category (preference, decision, fact)
            importance: Importance score (0-1)
            metadata: Additional metadata
            
        Returns:
            Memory ID
        """
        memory_id = hashlib.md5(text.encode()).hexdigest()[:12]
        embedding = self.embed_text(text)
        
        meta = metadata or {}
        meta.update({
            "category": category,
            "importance": importance
        })
        
        memory = EmbeddedMemory(
            id=memory_id,
            text=text,
            embedding=embedding,
            metadata=meta
        )
        
        self._local_cache[memory_id] = memory
        return memory_id
    
    def search_memories(self, query: str, limit: int = 5,
                        min_score: float = 0.3) -> List[Dict[str, Any]]:
        """Search stored memories by semantic similarity.
        
        Args:
            query: Search query
            limit: Maximum results
            min_score: Minimum similarity score
            
        Returns:
            List of matching memories with scores
        """
        query_embedding = self.embed_text(query)
        
        results = []
        for memory in self._local_cache.values():
            score = self.calculate_similarity(query_embedding, memory.embedding)
            if score >= min_score:
                results.append({
                    "id": memory.id,
                    "text": memory.text,
                    "score": score,
                    "metadata": memory.metadata
                })
        
        # Sort by score
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]
    
    def get_memory(self, memory_id: str) -> Optional[EmbeddedMemory]:
        """Get a specific memory by ID.
        
        Args:
            memory_id: Memory ID
            
        Returns:
            EmbeddedMemory or None
        """
        return self._local_cache.get(memory_id)
    
    def delete_memory(self, memory_id: str) -> bool:
        """Delete a memory by ID.
        
        Args:
            memory_id: Memory ID
            
        Returns:
            True if deleted, False if not found
        """
        if memory_id in self._local_cache:
            del self._local_cache[memory_id]
            return True
        return False
    
    def list_memories(self, category: Optional[str] = None) -> List[Dict[str, Any]]:
        """List all stored memories.
        
        Args:
            category: Optional category filter
            
        Returns:
            List of memory summaries
        """
        results = []
        for memory in self._local_cache.values():
            if category is None or memory.metadata.get("category") == category:
                results.append({
                    "id": memory.id,
                    "text": memory.text[:100] + "..." if len(memory.text) > 100 else memory.text,
                    "category": memory.metadata.get("category"),
                    "importance": memory.metadata.get("importance")
                })
        return results
    
    def get_stats(self) -> Dict[str, Any]:
        """Get embedding manager statistics.
        
        Returns:
            Statistics dictionary
        """
        categories = {}
        for memory in self._local_cache.values():
            cat = memory.metadata.get("category", "unknown")
            categories[cat] = categories.get(cat, 0) + 1
        
        return {
            "total_memories": len(self._local_cache),
            "categories": categories,
            "embedding_dim": 16  # Mock dimension
        }
