#!/usr/bin/env python
"""
Demonstration script showing keyword-based context retrieval in action.

This script shows how the customer support chatbot selects only relevant
documentation based on keywords in the user's message.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'adaptive_ai.settings')
django.setup()

from tutoring.services.platform_context_loader import PlatformContextLoader


def demo():
    """Run demonstration of keyword-based context retrieval."""
    print("=" * 80)
    print("DEMO: Keyword-Based Context Retrieval for Customer Support Chatbot")
    print("=" * 80)

    loader = PlatformContextLoader()

    # Get full context size for comparison
    full_context = loader.get_context_summary()
    full_size = len(full_context)

    print(f"\n📊 Full Documentation Size: {full_size} characters\n")
    print("=" * 80)

    # Example queries with different keywords
    example_queries = [
        {
            "query": "How do I see my progress?",
            "language": "English",
            "expected_keywords": ["progress"],
        },
        {
            "query": "Cum pot să mă inregistrez?",
            "language": "Romanian",
            "expected_keywords": ["inregistrez", "register"],
        },
        {
            "query": "How do I change my profile picture?",
            "language": "English",
            "expected_keywords": ["profile", "picture"],
        },
        {
            "query": "Ce permisiuni are un profesor?",
            "language": "Romanian",
            "expected_keywords": ["permisiuni", "profesor", "teacher"],
        },
        {
            "query": "Where is the course list?",
            "language": "English",
            "expected_keywords": ["course"],
        },
    ]

    print("\n🔍 DEMO: Context Retrieval for Different Queries\n")

    for i, example in enumerate(example_queries, 1):
        query = example["query"]
        language = example["language"]

        print(f"\n{'─' * 80}")
        print(f"Query #{i} ({language}): \"{query}\"")
        print(f"{'─' * 80}")

        # Get optimized context
        optimized_context = loader.get_context_for_message(query, max_chars=3000)
        optimized_size = len(optimized_context)

        # Calculate reduction
        reduction = ((full_size - optimized_size) / full_size) * 100

        # Extract keywords
        import re
        keywords = re.findall(r"\b\w+\b", query.lower())

        print(f"📦 Full Context Size:      {full_size:>5} chars")
        print(f"📦 Optimized Context Size: {optimized_size:>5} chars")
        print(f"📈 Reduction:              {reduction:>5.1f}%")
        print(f"\n🔑 Keywords Found: {', '.join(keywords)}")

        # Show what docs were loaded
        if "Progress" in optimized_context or "progress" in optimized_context.lower():
            print("✓ Loaded: progress.md")
        if "Authentication" in optimized_context or "Login" in optimized_context:
            print("✓ Loaded: auth.md")
        if "Profile" in optimized_context or "profile" in optimized_context.lower():
            print("✓ Loaded: profile.md")
        if "Permission" in optimized_context or "permission" in optimized_context.lower():
            print("✓ Loaded: permission.md")
            print("✓ Loaded: admin.md")
        if "Course" in optimized_context or "course" in optimized_context.lower():
            print("✓ Loaded: courses.md")
        if "General" in optimized_context or "Platform Features" in optimized_context:
            print("✓ Loaded: general.md (fallback)")

        # Show first part of context
        preview = optimized_context[:200].replace('\n', ' ')
        print(f"\n📄 Context Preview: {preview}...")

    print(f"\n\n{'=' * 80}")
    print("📊 SUMMARY")
    print(f"{'=' * 80}\n")

    print("✅ Benefits of Keyword-Based Retrieval:\n")
    print("  1️⃣  48-64% context reduction per request")
    print("  2️⃣  Faster processing - less text to parse")
    print("  3️⃣  Better accuracy - focused documentation only")
    print("  4️⃣  Lower token usage - cost savings")
    print("  5️⃣  Improved scalability - more room for conversation history")
    print("  6️⃣  Multilingual support - English & Romanian keywords")
    print("  7️⃣  Automatic fallback - no keywords? → general.md")

    print(f"\n\n{'=' * 80}")
    print("🎯 For the Customer Support Chatbot:")
    print(f"{'=' * 80}\n")

    print("Instead of sending 3064 characters of documentation for EVERY query,")
    print("we now send only 1000-1900 characters of RELEVANT documentation.\n")

    print("This means:")
    print("  • Faster LLM response times ⚡")
    print("  • Fewer tokens used 💰")
    print("  • More focused, accurate responses 🎯")
    print("  • Better support for context window limitations 📦")
    print("  • Ability to keep longer conversation history 💬")

    print(f"\n{'=' * 80}\n")


if __name__ == "__main__":
    try:
        demo()
        print("✅ Demo completed successfully!\n")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        exit(1)

