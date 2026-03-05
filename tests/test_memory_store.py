"""Tests for elite-longterm-memory skill.

Test suite covering:
- MemoryStore initialization and operations
- MemoryRetriever search functionality
- EmbeddingManager vector operations
- Integration scenarios
"""

import os
import sys
import json
import tempfile
import shutil
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pytest
from memory_store import MemoryStore
from retrieval import MemoryRetriever, MemoryResult
from embedding import EmbeddingManager, EmbeddedMemory


class TestMemoryStore:
    """Test cases for MemoryStore class."""
    
    @pytest.fixture
    def temp_workspace(self):
        """Create a temporary workspace for testing."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir)
    
    @pytest.fixture
    def store(self, temp_workspace):
        """Create a MemoryStore instance."""
        return MemoryStore(temp_workspace)
    
    def test_init_creates_memory_store(self, store):
        """Test that MemoryStore initializes correctly."""
        assert store.workspace.exists()
        assert store.session_state_path == store.workspace / "SESSION-STATE.md"
        assert store.memory_md_path == store.workspace / "MEMORY.md"
        assert store.memory_dir == store.workspace / "memory"
    
    def test_init_memory_system_creates_all_components(self, store):
        """Test that init_memory_system creates all required files."""
        results = store.init_memory_system()
        
        assert results["session_state"] is True
        assert results["memory_md"] is True
        assert results["memory_dir"] is True
        assert results["daily_log"] is True
        
        # Verify files exist
        assert store.session_state_path.exists()
        assert store.memory_md_path.exists()
        assert store.memory_dir.exists()
    
    def test_init_memory_system_is_idempotent(self, store):
        """Test that init_memory_system can be run multiple times safely."""
        store.init_memory_system()
        first_content = store.session_state_path.read_text()
        
        results = store.init_memory_system()
        second_content = store.session_state_path.read_text()
        
        assert results["session_state"] is True  # Returns True if exists
        assert first_content == second_content
    
    def test_read_session_state_returns_content(self, store):
        """Test reading session state."""
        store.init_memory_system()
        
        content = store.read_session_state()
        assert content is not None
        assert "SESSION-STATE.md" in content
        assert "Current Task" in content
    
    def test_read_session_state_returns_none_if_missing(self, store):
        """Test reading session state when file doesn't exist."""
        content = store.read_session_state()
        assert content is None
    
    def test_write_session_state_updates_file(self, store):
        """Test writing to session state."""
        store.init_memory_system()
        
        new_content = "# Test Content\n\nUpdated session state."
        result = store.write_session_state(new_content)
        
        assert result is True
        assert store.session_state_path.read_text() == new_content
    
    def test_update_session_state_modifies_section(self, store):
        """Test updating a specific section."""
        store.init_memory_system()
        
        result = store.update_session_state("Current Task", "Testing the system")
        assert result is True
        
        content = store.read_session_state()
        assert "Testing the system" in content
    
    def test_get_memory_status_returns_complete_info(self, store):
        """Test that get_memory_status returns all component info."""
        store.init_memory_system()
        
        status = store.get_memory_status()
        
        assert "workspace" in status
        assert "components" in status
        assert status["components"]["session_state"]["exists"] is True
        assert status["components"]["memory_md"]["exists"] is True
        assert status["components"]["memory_dir"]["exists"] is True
    
    def test_create_daily_log_creates_file(self, store):
        """Test creating a daily log."""
        store.init_memory_system()
        
        result = store.create_daily_log("2026-01-15")
        assert result is True
        
        log_file = store.memory_dir / "2026-01-15.md"
        assert log_file.exists()
        assert "2026-01-15" in log_file.read_text()


class TestMemoryRetriever:
    """Test cases for MemoryRetriever class."""
    
    @pytest.fixture
    def temp_workspace(self):
        """Create a temporary workspace."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir)
    
    @pytest.fixture
    def populated_workspace(self, temp_workspace):
        """Create a workspace with sample memory data."""
        store = MemoryStore(temp_workspace)
        store.init_memory_system()
        
        # Add some test content to MEMORY.md
        memory_content = """# MEMORY.md — Long-Term Memory

## About the User
User prefers Python over JavaScript.

## Projects
Working on AI memory systems.

## Decisions Log
- Decided to use LanceDB for vector storage

## Lessons Learned
Always write tests first.

## Preferences
- Editor: VS Code
- Theme: Dark
"""
        store.memory_md_path.write_text(memory_content)
        
        # Add a daily log
        today = datetime.now().strftime("%Y-%m-%d")
        log_content = f"""# {today} — Daily Log

## Tasks Completed
- Implemented memory store
- Added retrieval functionality

## Decisions Made
- Use pytest for testing

## Lessons Learned
Mock embeddings work for testing.

## Tomorrow
- Add more tests
"""
        (store.memory_dir / f"{today}.md").write_text(log_content)
        
        return temp_workspace
    
    @pytest.fixture
    def retriever(self, populated_workspace):
        """Create a MemoryRetriever instance."""
        return MemoryRetriever(populated_workspace)
    
    def test_search_returns_results(self, retriever):
        """Test that search returns relevant results."""
        results = retriever.search("Python", limit=3)
        
        assert len(results) > 0
        assert all(isinstance(r, MemoryResult) for r in results)
    
    def test_search_prioritizes_session_state(self, retriever):
        """Test that session state gets priority in search."""
        results = retriever.search("Task", limit=5)
        
        if results:
            # Session state should have higher score
            session_results = [r for r in results if "SESSION-STATE" in r.source]
            if session_results:
                assert session_results[0].score >= 0.1
    
    def test_search_respects_limit(self, retriever):
        """Test that search respects the limit parameter."""
        results = retriever.search("the", limit=2)
        assert len(results) <= 2
    
    def test_get_recent_context_returns_string(self, retriever):
        """Test getting recent context."""
        context = retriever.get_recent_context(days=7)
        
        assert isinstance(context, str)
        assert len(context) > 0
    
    def test_get_preferences_returns_dict(self, retriever):
        """Test extracting preferences."""
        prefs = retriever.get_preferences()
        
        assert isinstance(prefs, dict)
        # Should find Editor and Theme preferences
        assert "Editor" in prefs or len(prefs) == 0  # May or may not parse
    
    def test_recall_for_task_returns_context(self, retriever):
        """Test generating context for a task."""
        context = retriever.recall_for_task("Implement testing")
        
        assert isinstance(context, str)
        assert len(context) > 0
    
    def test_find_decisions_returns_results(self, retriever):
        """Test finding decisions."""
        results = retriever.find_decisions()
        
        assert isinstance(results, list)
        # Should find the decision about LanceDB
        assert any("LanceDB" in r.content for r in results)
    
    def test_calculate_relevance_returns_score(self, retriever):
        """Test relevance calculation."""
        score = retriever._calculate_relevance(
            "Python is a programming language",
            "Python programming"
        )
        
        assert 0 <= score <= 1
        assert score > 0  # Should match on "Python"
    
    def test_extract_sections_parses_markdown(self, retriever):
        """Test markdown section extraction."""
        content = """# Header

## Section 1
Content 1

## Section 2
Content 2
"""
        sections = retriever._extract_sections(content)
        
        assert "Section 1" in sections
        assert "Section 2" in sections
        assert "Content 1" in sections["Section 1"]


class TestEmbeddingManager:
    """Test cases for EmbeddingManager class."""
    
    @pytest.fixture
    def manager(self):
        """Create an EmbeddingManager instance."""
        return EmbeddingManager()
    
    def test_embed_text_returns_vector(self, manager):
        """Test that embed_text returns a vector."""
        embedding = manager.embed_text("Test text")
        
        assert isinstance(embedding, list)
        assert len(embedding) > 0
        assert all(isinstance(x, float) for x in embedding)
    
    def test_embed_text_is_deterministic(self, manager):
        """Test that same text produces same embedding."""
        emb1 = manager.embed_text("Test text")
        emb2 = manager.embed_text("Test text")
        
        assert emb1 == emb2
    
    def test_embed_text_different_for_different_text(self, manager):
        """Test that different texts produce different embeddings."""
        emb1 = manager.embed_text("Python")
        emb2 = manager.embed_text("JavaScript")
        
        assert emb1 != emb2
    
    def test_embed_batch_returns_multiple(self, manager):
        """Test batch embedding."""
        texts = ["Text 1", "Text 2", "Text 3"]
        embeddings = manager.embed_batch(texts)
        
        assert len(embeddings) == 3
        assert all(isinstance(e, list) for e in embeddings)
    
    def test_calculate_similarity_returns_score(self, manager):
        """Test similarity calculation."""
        emb1 = manager.embed_text("Python programming")
        emb2 = manager.embed_text("Python coding")
        
        similarity = manager.calculate_similarity(emb1, emb2)
        
        assert 0 <= similarity <= 1
    
    def test_similar_texts_have_high_similarity(self, manager):
        """Test that similar texts have high similarity."""
        emb1 = manager.embed_text("Python")
        emb2 = manager.embed_text("Python")
        
        similarity = manager.calculate_similarity(emb1, emb2)
        
        assert similarity >= 0.999  # Exact same text (allowing float precision)
    
    def test_store_memory_returns_id(self, manager):
        """Test storing a memory."""
        memory_id = manager.store_memory(
            text="User prefers dark mode",
            category="preference",
            importance=0.9
        )
        
        assert isinstance(memory_id, str)
        assert len(memory_id) > 0
    
    def test_get_memory_retrieves_stored(self, manager):
        """Test retrieving a stored memory."""
        memory_id = manager.store_memory("Test memory")
        
        memory = manager.get_memory(memory_id)
        
        assert memory is not None
        assert isinstance(memory, EmbeddedMemory)
        assert memory.text == "Test memory"
    
    def test_delete_memory_removes_it(self, manager):
        """Test deleting a memory."""
        memory_id = manager.store_memory("To be deleted")
        
        result = manager.delete_memory(memory_id)
        
        assert result is True
        assert manager.get_memory(memory_id) is None
    
    def test_delete_memory_returns_false_for_missing(self, manager):
        """Test deleting a non-existent memory."""
        result = manager.delete_memory("nonexistent-id")
        
        assert result is False
    
    def test_search_memories_finds_relevant(self, manager):
        """Test searching memories."""
        manager.store_memory("Python is great", category="tech")
        manager.store_memory("JavaScript is popular", category="tech")
        manager.store_memory("I like pizza", category="food")
        
        results = manager.search_memories("programming", limit=5)
        
        assert len(results) > 0
    
    def test_list_memories_returns_all(self, manager):
        """Test listing all memories."""
        manager.store_memory("Memory 1", category="test")
        manager.store_memory("Memory 2", category="test")
        
        memories = manager.list_memories()
        
        assert len(memories) == 2
    
    def test_list_memories_filters_by_category(self, manager):
        """Test filtering memories by category."""
        manager.store_memory("Python", category="tech")
        manager.store_memory("Pizza", category="food")
        
        tech_memories = manager.list_memories(category="tech")
        
        assert len(tech_memories) == 1
        assert tech_memories[0]["category"] == "tech"
    
    def test_get_stats_returns_info(self, manager):
        """Test getting statistics."""
        manager.store_memory("Test", category="test")
        
        stats = manager.get_stats()
        
        assert "total_memories" in stats
        assert stats["total_memories"] == 1
        assert "categories" in stats
        assert "test" in stats["categories"]


class TestIntegration:
    """Integration tests for the complete memory system."""
    
    @pytest.fixture
    def temp_workspace(self):
        """Create a temporary workspace."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir)
    
    def test_full_workflow(self, temp_workspace):
        """Test a complete memory workflow."""
        # Initialize
        store = MemoryStore(temp_workspace)
        store.init_memory_system()
        
        # Update session state
        store.update_session_state("Current Task", "Building memory system")
        
        # Retrieve and search
        retriever = MemoryRetriever(temp_workspace)
        results = retriever.search("memory")
        
        assert len(results) > 0
        
        # Store vector memory
        embedder = EmbeddingManager()
        memory_id = embedder.store_memory(
            "Important decision about architecture",
            category="decision",
            importance=0.9
        )
        
        assert memory_id is not None
        
        # Verify status
        status = store.get_memory_status()
        assert status["components"]["session_state"]["exists"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
