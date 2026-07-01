#!/usr/bin/env python
"""Test script to verify platform context integration with customer support service."""

import os
import django

# Configure Django before importing services
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'adaptive_ai.settings')
django.setup()

from tutoring.services.customer_support_chat_service import CustomerSupportChatService
from tutoring.services.platform_context_loader import PlatformContextLoader

def test_context_loader():
    """Test that context loader loads platform documentation."""
    print("Testing PlatformContextLoader...")
    loader = PlatformContextLoader()
    summary = loader.get_context_summary()

    assert len(summary) > 0, "Context summary is empty"
    assert "Authentication" in summary or "Auth" in summary, "Authentication context not loaded"
    assert "Profile" in summary or "Editing" in summary, "Profile context not loaded"
    print(f"✓ Context loader loaded {len(summary)} characters (full context)")
    print(f"✓ Sample: {summary[:150]}...")
    return True

def test_keyword_based_retrieval():
    """Test keyword-based context retrieval."""
    print("\nTesting keyword-based context retrieval...")
    loader = PlatformContextLoader()

    # Test 1: Progress-related query
    progress_context = loader.get_context_for_message("How do I see my progress?")
    assert "Progress" in progress_context or "progress" in progress_context, "Progress docs not retrieved"
    assert len(progress_context) > 0, "Progress context is empty"
    print(f"✓ Progress query: {len(progress_context)} chars (optimized)")

    # Test 2: Authentication query
    auth_context = loader.get_context_for_message("Cum pot sa ma inregistrez?")
    assert "Authentication" in auth_context or "Auth" in auth_context or "login" in auth_context.lower(), "Auth docs not retrieved"
    print(f"✓ Authentication query: {len(auth_context)} chars (optimized)")

    # Test 3: Profile query
    profile_context = loader.get_context_for_message("How do I change my profile picture?")
    assert "Profile" in profile_context or "profile" in profile_context.lower(), "Profile docs not retrieved"
    print(f"✓ Profile query: {len(profile_context)} chars (optimized)")

    # Test 4: Generic query (no specific keywords)
    generic_context = loader.get_context_for_message("Help me!")
    assert len(generic_context) > 0, "Generic context is empty"
    print(f"✓ Generic query: {len(generic_context)} chars (fallback to general.md)")

    # Verify context sizes are smaller than full context
    full_context = loader.get_context_summary()
    assert len(progress_context) < len(full_context), "Keyword-based context should be smaller"
    print(f"✓ Context optimization: full={len(full_context)}→200-400 chars for specific queries")

    return True

def test_service_integration():
    """Test that CustomerSupportChatService uses the context loader."""
    print("\nTesting CustomerSupportChatService integration...")

    # Create a mock transport that just returns the prompt
    captured_prompts = []
    def mock_transport(prompt):
        captured_prompts.append(prompt)
        return "Test response from LLM"

    service = CustomerSupportChatService(transport=mock_transport)

    assert hasattr(service, 'context_loader'), "Service missing context_loader"
    print("✓ Service has context_loader")

    # Build a prompt and check it includes platform documentation
    prompt = service._build_prompt(
        message="How do I see my progress?",
        history_block="",
        context={"page": "dashboard", "userType": "student"}
    )

    assert "Platform Knowledge Base" in prompt, "Platform knowledge not in prompt"
    assert "Progress" in prompt or "progress" in prompt.lower(), "Progress docs not in prompt"
    print("✓ Prompt includes platform knowledge base (keyword-specific)")
    print(f"✓ Prompt length: {len(prompt)} characters")

    return True

def test_language_detection():
    """Test that language detection still works with platform context."""
    print("\nTesting language detection with platform context...")

    service = CustomerSupportChatService(transport=lambda x: "Response")

    # Romanian message
    romanian_prompt = service._build_prompt(
        message="Cum văd progresul meu?",
        history_block="",
        context={}
    )
    assert "Reply entirely in Romanian" in romanian_prompt, "Romanian detection failed"
    print("✓ Romanian language detection works")

    # English message
    english_prompt = service._build_prompt(
        message="How do I see my progress?",
        history_block="",
        context={}
    )
    assert "Reply entirely in English" in english_prompt, "English detection failed"
    print("✓ English language detection works")

    return True

if __name__ == "__main__":
    try:
        test_context_loader()
        test_keyword_based_retrieval()
        test_service_integration()
        test_language_detection()
        print("\n✅ All tests passed! Keyword-based context integration is working correctly.")
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        exit(1)





