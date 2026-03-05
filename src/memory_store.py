"""Memory Store - Core implementation for elite longterm memory.

Handles storage and retrieval of memories across different tiers:
- Hot RAM (SESSION-STATE.md)
- Warm Store (LanceDB vectors)
- Cold Store (Git-Notes)
- Curated Archive (MEMORY.md + daily/)
"""

import os
import json
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any, List


class MemoryStore:
    """Core memory store managing all memory tiers."""
    
    def __init__(self, workspace_path: str = "."):
        self.workspace = Path(workspace_path).resolve()
        self.session_state_path = self.workspace / "SESSION-STATE.md"
        self.memory_md_path = self.workspace / "MEMORY.md"
        self.memory_dir = self.workspace / "memory"
        
    def init_memory_system(self) -> Dict[str, bool]:
        """Initialize the complete memory system in the workspace.
        
        Returns:
            Dict mapping component names to success status.
        """
        results = {}
        
        # Create SESSION-STATE.md
        results["session_state"] = self._init_session_state()
        
        # Create MEMORY.md
        results["memory_md"] = self._init_memory_md()
        
        # Create memory directory
        results["memory_dir"] = self._init_memory_dir()
        
        # Create today's log
        results["daily_log"] = self._init_daily_log()
        
        return results
    
    def _init_session_state(self) -> bool:
        """Initialize SESSION-STATE.md (Hot RAM)."""
        if self.session_state_path.exists():
            return True
            
        template = f"""# SESSION-STATE.md — Active Working Memory

This file is the agent's "RAM" — survives compaction, restarts, distractions.
Chat history is a BUFFER. This file is STORAGE.

## Current Task
[None]

## Key Context
[None yet]

## Pending Actions
- [ ] None

## Recent Decisions
[None yet]

---
*Last updated: {datetime.now().isoformat()}*
"""
        try:
            self.session_state_path.write_text(template)
            return True
        except Exception:
            return False
    
    def _init_memory_md(self) -> bool:
        """Initialize MEMORY.md (Curated Archive)."""
        if self.memory_md_path.exists():
            return True
            
        template = """# MEMORY.md — Long-Term Memory

## About the User
[Add user preferences, communication style, etc.]

## Projects
[Active projects and their status]

## Decisions Log
[Important decisions and why they were made]

## Lessons Learned
[Mistakes to avoid, patterns that work]

## Preferences
[Tools, frameworks, workflows the user prefers]

---
*Curated memory — distill insights from daily logs here*
"""
        try:
            self.memory_md_path.write_text(template)
            return True
        except Exception:
            return False
    
    def _init_memory_dir(self) -> bool:
        """Initialize memory/ directory."""
        try:
            self.memory_dir.mkdir(exist_ok=True)
            return True
        except Exception:
            return False
    
    def _init_daily_log(self) -> bool:
        """Initialize today's daily log."""
        today = datetime.now().strftime("%Y-%m-%d")
        today_file = self.memory_dir / f"{today}.md"
        
        if today_file.exists():
            return True
            
        template = f"""# {today} — Daily Log

## Tasks Completed
- 

## Decisions Made
- 

## Lessons Learned
- 

## Tomorrow
- 
"""
        try:
            today_file.write_text(template)
            return True
        except Exception:
            return False
    
    def read_session_state(self) -> Optional[str]:
        """Read the current session state."""
        if not self.session_state_path.exists():
            return None
        return self.session_state_path.read_text()
    
    def write_session_state(self, content: str) -> bool:
        """Write to session state (WAL protocol)."""
        try:
            self.session_state_path.write_text(content)
            return True
        except Exception:
            return False
    
    def update_session_state(self, section: str, content: str) -> bool:
        """Update a specific section in SESSION-STATE.md.
        
        Args:
            section: Section name (e.g., "Current Task", "Key Context")
            content: New content for the section
        """
        current = self.read_session_state()
        if current is None:
            return False
        
        lines = current.split("\n")
        new_lines = []
        in_section = False
        section_found = False
        
        for line in lines:
            if line.startswith(f"## {section}"):
                in_section = True
                section_found = True
                new_lines.append(line)
                new_lines.append(content)
            elif in_section and line.startswith("## "):
                in_section = False
                new_lines.append(line)
            elif not in_section:
                new_lines.append(line)
        
        if not section_found:
            # Append section if not found
            new_lines.append(f"\n## {section}")
            new_lines.append(content)
        
        # Update timestamp
        text = "\n".join(new_lines)
        text = text.replace(
            "*Last updated:",
            f"*Last updated: {datetime.now().isoformat()}"
        )
        
        return self.write_session_state(text)
    
    def get_memory_status(self) -> Dict[str, Any]:
        """Get comprehensive memory system status."""
        status = {
            "workspace": str(self.workspace),
            "components": {}
        }
        
        # SESSION-STATE.md
        if self.session_state_path.exists():
            stat = self.session_state_path.stat()
            status["components"]["session_state"] = {
                "exists": True,
                "size_kb": round(stat.st_size / 1024, 1),
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat()
            }
        else:
            status["components"]["session_state"] = {"exists": False}
        
        # MEMORY.md
        if self.memory_md_path.exists():
            stat = self.memory_md_path.stat()
            lines = len(self.memory_md_path.read_text().split("\n"))
            status["components"]["memory_md"] = {
                "exists": True,
                "lines": lines,
                "size_kb": round(stat.st_size / 1024, 1)
            }
        else:
            status["components"]["memory_md"] = {"exists": False}
        
        # memory/ directory
        if self.memory_dir.exists():
            md_files = list(self.memory_dir.glob("*.md"))
            status["components"]["memory_dir"] = {
                "exists": True,
                "daily_logs": len(md_files)
            }
        else:
            status["components"]["memory_dir"] = {"exists": False}
        
        # LanceDB
        lancedb_path = Path.home() / ".openclaw" / "memory" / "lancedb"
        status["components"]["lancedb"] = {
            "exists": lancedb_path.exists()
        }
        
        return status
    
    def store_decision(self, decision: str, category: str = "general", 
                       importance: str = "medium") -> bool:
        """Store a decision in Git-Notes (Cold Store).
        
        Args:
            decision: The decision text
            category: Category tag (e.g., "tech", "design")
            importance: Importance level (h/m/l)
        """
        try:
            memory_script = Path(__file__).parent.parent / "bin" / "elite-memory.js"
            if memory_script.exists():
                # Use the Node.js script if available
                return False  # Placeholder for Node.js integration
            
            # Fallback: Append to decisions in MEMORY.md
            return self._append_to_memory_md("Decisions Log", f"- [{category}] {decision}")
        except Exception:
            return False
    
    def _append_to_memory_md(self, section: str, content: str) -> bool:
        """Append content to a section in MEMORY.md."""
        if not self.memory_md_path.exists():
            return False
        
        text = self.memory_md_path.read_text()
        lines = text.split("\n")
        new_lines = []
        in_section = False
        
        for line in lines:
            new_lines.append(line)
            if line.startswith(f"## {section}"):
                in_section = True
            elif in_section and line.startswith("## "):
                in_section = False
            elif in_section and line.strip() == "":
                new_lines.append(content)
                in_section = False
        
        self.memory_md_path.write_text("\n".join(new_lines))
        return True
    
    def create_daily_log(self, date: Optional[str] = None) -> bool:
        """Create a daily log file for the given date."""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        log_file = self.memory_dir / f"{date}.md"
        if log_file.exists():
            return True
        
        template = f"""# {date} — Daily Log

## Tasks Completed
- 

## Decisions Made
- 

## Lessons Learned
- 

## Tomorrow
- 
"""
        try:
            log_file.write_text(template)
            return True
        except Exception:
            return False
