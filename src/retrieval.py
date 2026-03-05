"""Retrieval - Memory search and retrieval functionality.

Handles semantic search across memory tiers:
- Vector search via LanceDB
- Keyword search in markdown files
- Context retrieval for agent prompts
"""

import os
import re
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass


@dataclass
class MemoryResult:
    """A single memory retrieval result."""
    content: str
    source: str
    score: float
    metadata: Dict[str, Any]


class MemoryRetriever:
    """Retrieve memories from various storage tiers."""
    
    def __init__(self, workspace_path: str = "."):
        self.workspace = Path(workspace_path).resolve()
        self.memory_dir = self.workspace / "memory"
        self.memory_md_path = self.workspace / "MEMORY.md"
        self.session_state_path = self.workspace / "SESSION-STATE.md"
        
    def search(self, query: str, limit: int = 5) -> List[MemoryResult]:
        """Search across all memory tiers.
        
        Args:
            query: Search query
            limit: Maximum number of results
            
        Returns:
            List of memory results sorted by relevance
        """
        results = []
        
        # Search SESSION-STATE.md (highest priority)
        session_results = self._search_session_state(query)
        results.extend(session_results)
        
        # Search MEMORY.md
        memory_results = self._search_memory_md(query)
        results.extend(memory_results)
        
        # Search daily logs
        daily_results = self._search_daily_logs(query)
        results.extend(daily_results)
        
        # Sort by score and limit
        results.sort(key=lambda x: x.score, reverse=True)
        return results[:limit]
    
    def _search_session_state(self, query: str) -> List[MemoryResult]:
        """Search SESSION-STATE.md for relevant context."""
        results = []
        
        if not self.session_state_path.exists():
            return results
        
        content = self.session_state_path.read_text()
        score = self._calculate_relevance(content, query)
        
        if score > 0.1:
            results.append(MemoryResult(
                content=content,
                source="SESSION-STATE.md",
                score=score * 1.5,  # Boost session state priority
                metadata={"type": "hot_ram"}
            ))
        
        return results
    
    def _search_memory_md(self, query: str) -> List[MemoryResult]:
        """Search MEMORY.md for relevant context."""
        results = []
        
        if not self.memory_md_path.exists():
            return results
        
        content = self.memory_md_path.read_text()
        sections = self._extract_sections(content)
        
        for section_name, section_content in sections.items():
            score = self._calculate_relevance(section_content, query)
            if score > 0.2:
                results.append(MemoryResult(
                    content=section_content[:500],  # Truncate long sections
                    source=f"MEMORY.md#{section_name}",
                    score=score,
                    metadata={"type": "curated_archive", "section": section_name}
                ))
        
        return results
    
    def _search_daily_logs(self, query: str) -> List[MemoryResult]:
        """Search daily log files."""
        results = []
        
        if not self.memory_dir.exists():
            return results
        
        log_files = sorted(self.memory_dir.glob("*.md"), reverse=True)[:7]  # Last 7 days
        
        for log_file in log_files:
            content = log_file.read_text()
            score = self._calculate_relevance(content, query)
            
            if score > 0.3:
                results.append(MemoryResult(
                    content=content[:800],
                    source=f"memory/{log_file.name}",
                    score=score * 0.9,  # Slight penalty for older content
                    metadata={"type": "daily_log", "date": log_file.stem}
                ))
        
        return results
    
    def _calculate_relevance(self, content: str, query: str) -> float:
        """Calculate relevance score between content and query.
        
        Simple keyword-based scoring. In production, this would use
        vector similarity via LanceDB.
        """
        content_lower = content.lower()
        query_terms = query.lower().split()
        
        if not query_terms:
            return 0.0
        
        # Exact match bonus
        if query.lower() in content_lower:
            base_score = 0.5
        else:
            base_score = 0.0
        
        # Term frequency scoring
        matches = sum(1 for term in query_terms if term in content_lower)
        term_score = matches / len(query_terms)
        
        # Combine scores
        return min(1.0, base_score + term_score * 0.5)
    
    def _extract_sections(self, content: str) -> Dict[str, str]:
        """Extract markdown sections from content."""
        sections = {}
        current_section = "Header"
        current_content = []
        
        for line in content.split("\n"):
            if line.startswith("## "):
                if current_content:
                    sections[current_section] = "\n".join(current_content)
                current_section = line[3:].strip()
                current_content = []
            else:
                current_content.append(line)
        
        if current_content:
            sections[current_section] = "\n".join(current_content)
        
        return sections
    
    def get_recent_context(self, days: int = 7) -> str:
        """Get recent context from daily logs.
        
        Args:
            days: Number of days to look back
            
        Returns:
            Concatenated context from recent logs
        """
        if not self.memory_dir.exists():
            return ""
        
        log_files = sorted(self.memory_dir.glob("*.md"), reverse=True)[:days]
        contexts = []
        
        for log_file in log_files:
            content = log_file.read_text()
            # Extract just the key parts
            sections = self._extract_sections(content)
            summary = f"## {log_file.stem}\n"
            
            if "Tasks Completed" in sections:
                summary += sections["Tasks Completed"][:300]
            if "Decisions Made" in sections:
                summary += "\n" + sections["Decisions Made"][:300]
            
            contexts.append(summary)
        
        return "\n\n".join(contexts)
    
    def get_preferences(self) -> Dict[str, List[str]]:
        """Extract user preferences from MEMORY.md."""
        if not self.memory_md_path.exists():
            return {}
        
        content = self.memory_md_path.read_text()
        sections = self._extract_sections(content)
        
        preferences = {}
        if "Preferences" in sections:
            pref_text = sections["Preferences"]
            # Parse bullet points
            for line in pref_text.split("\n"):
                if line.strip().startswith("-") or line.strip().startswith("*"):
                    pref = line.strip()[1:].strip()
                    if ":" in pref:
                        key, value = pref.split(":", 1)
                        key = key.strip()
                        value = value.strip()
                        if key not in preferences:
                            preferences[key] = []
                        preferences[key].append(value)
        
        return preferences
    
    def recall_for_task(self, task_description: str) -> str:
        """Generate a context prompt for a given task.
        
        Args:
            task_description: Description of the current task
            
        Returns:
            Formatted context string for agent prompt
        """
        context_parts = []
        
        # Get session state
        if self.session_state_path.exists():
            session = self.session_state_path.read_text()
            context_parts.append("## Current Session State\n" + session[:1000])
        
        # Search for relevant memories
        results = self.search(task_description, limit=3)
        if results:
            context_parts.append("## Relevant Prior Context")
            for r in results:
                context_parts.append(f"From {r.source}:\n{r.content[:400]}")
        
        # Get preferences
        prefs = self.get_preferences()
        if prefs:
            context_parts.append("## User Preferences")
            for key, values in prefs.items():
                context_parts.append(f"- {key}: {', '.join(values)}")
        
        return "\n\n".join(context_parts)
    
    def find_decisions(self, topic: Optional[str] = None) -> List[MemoryResult]:
        """Find decisions related to a topic.
        
        Args:
            topic: Optional topic filter
            
        Returns:
            List of decision memory results
        """
        results = []
        
        # Search MEMORY.md decisions section
        if self.memory_md_path.exists():
            content = self.memory_md_path.read_text()
            sections = self._extract_sections(content)
            
            if "Decisions Log" in sections:
                decisions_text = sections["Decisions Log"]
                
                if topic:
                    score = self._calculate_relevance(decisions_text, topic)
                    if score > 0.2:
                        results.append(MemoryResult(
                            content=decisions_text,
                            source="MEMORY.md#Decisions Log",
                            score=score,
                            metadata={"type": "decisions"}
                        ))
                else:
                    results.append(MemoryResult(
                        content=decisions_text,
                        source="MEMORY.md#Decisions Log",
                        score=1.0,
                        metadata={"type": "decisions"}
                    ))
        
        return results
