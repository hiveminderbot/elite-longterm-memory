"""CLI entry point for elite-longterm-memory skill.

Provides command-line interface for memory operations.
"""

import argparse
import json
import sys
from pathlib import Path

try:
    from .memory_store import MemoryStore
    from .retrieval import MemoryRetriever
    from .embedding import EmbeddingManager
except ImportError:
    from memory_store import MemoryStore
    from retrieval import MemoryRetriever
    from embedding import EmbeddingManager


def cmd_init(args):
    """Initialize memory system."""
    store = MemoryStore(args.workspace)
    results = store.init_memory_system()
    
    print("🧠 Initializing Elite Longterm Memory...\n")
    for component, success in results.items():
        status = "✓" if success else "✗"
        print(f"{status} {component}")
    
    if all(results.values()):
        print("\n🎉 Elite Longterm Memory initialized!")
    else:
        print("\n⚠️  Some components failed to initialize")
        return 1
    return 0


def cmd_status(args):
    """Check memory system status."""
    store = MemoryStore(args.workspace)
    status = store.get_memory_status()
    
    print("🧠 Elite Longterm Memory Status\n")
    print(f"Workspace: {status['workspace']}\n")
    
    for component, info in status["components"].items():
        if info.get("exists"):
            details = []
            if "size_kb" in info:
                details.append(f"{info['size_kb']}KB")
            if "lines" in info:
                details.append(f"{info['lines']} lines")
            if "daily_logs" in info:
                details.append(f"{info['daily_logs']} logs")
            
            detail_str = f" ({', '.join(details)})" if details else ""
            print(f"✓ {component}{detail_str}")
        else:
            print(f"✗ {component} missing")
    
    return 0


def cmd_search(args):
    """Search memories."""
    retriever = MemoryRetriever(args.workspace)
    results = retriever.search(args.query, limit=args.limit)
    
    if not results:
        print(f"No memories found for: {args.query}")
        return 0
    
    print(f"🔍 Search results for: {args.query}\n")
    for i, result in enumerate(results, 1):
        print(f"{i}. [{result.score:.2f}] {result.source}")
        preview = result.content[:200].replace("\n", " ")
        print(f"   {preview}...\n")
    
    return 0


def cmd_recall(args):
    """Generate context for a task."""
    retriever = MemoryRetriever(args.workspace)
    context = retriever.recall_for_task(args.task)
    
    print(context)
    return 0


def cmd_store(args):
    """Store a memory."""
    manager = EmbeddingManager()
    memory_id = manager.store_memory(
        text=args.text,
        category=args.category,
        importance=args.importance
    )
    
    print(f"✓ Stored memory: {memory_id}")
    return 0


def cmd_stats(args):
    """Show embedding stats."""
    manager = EmbeddingManager()
    stats = manager.get_stats()
    
    print("📊 Embedding Statistics\n")
    print(f"Total memories: {stats['total_memories']}")
    print(f"Embedding dimension: {stats['embedding_dim']}")
    
    if stats['categories']:
        print("\nBy category:")
        for cat, count in stats['categories'].items():
            print(f"  - {cat}: {count}")
    
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Elite Longterm Memory - Ultimate AI agent memory system"
    )
    parser.add_argument(
        "--workspace", "-w",
        default=".",
        help="Workspace path (default: current directory)"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # init
    init_parser = subparsers.add_parser("init", help="Initialize memory system")
    init_parser.set_defaults(func=cmd_init)
    
    # status
    status_parser = subparsers.add_parser("status", help="Check memory status")
    status_parser.set_defaults(func=cmd_status)
    
    # search
    search_parser = subparsers.add_parser("search", help="Search memories")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--limit", "-n", type=int, default=5,
                               help="Maximum results (default: 5)")
    search_parser.set_defaults(func=cmd_search)
    
    # recall
    recall_parser = subparsers.add_parser("recall", help="Recall context for task")
    recall_parser.add_argument("task", help="Task description")
    recall_parser.set_defaults(func=cmd_recall)
    
    # store
    store_parser = subparsers.add_parser("store", help="Store a memory")
    store_parser.add_argument("text", help="Memory text")
    store_parser.add_argument("--category", "-c", default="general",
                              help="Memory category")
    store_parser.add_argument("--importance", "-i", type=float, default=0.5,
                              help="Importance score (0-1)")
    store_parser.set_defaults(func=cmd_store)
    
    # stats
    stats_parser = subparsers.add_parser("stats", help="Show statistics")
    stats_parser.set_defaults(func=cmd_stats)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
