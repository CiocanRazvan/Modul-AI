"""Platform context loader for customer support chatbot."""

import os
import logging
import re
from pathlib import Path

logger = logging.getLogger(__name__)


class PlatformContextLoader:
    """Loads platform feature documentation from MD files with intelligent keyword-based retrieval."""

    # Mapping from keywords to relevant MD files
    KEYWORD_TO_FILES = {
        # Authentication & Account
        "login": ["auth.md"],
        "password": ["auth.md"],
        "register": ["auth.md"],
        "signup": ["auth.md"],
        "autentif": ["auth.md"],
        "cont": ["auth.md"],
        "reset": ["auth.md"],
        "forgot": ["auth.md"],
        "email": ["auth.md"],
        "credential": ["auth.md"],
        
        # Profile
        "profile": ["profile.md"],
        "picture": ["profile.md"],
        "avatar": ["profile.md"],
        "edit": ["profile.md"],
        "name": ["profile.md"],
        "nume": ["profile.md"],
        "poza": ["profile.md"],
        "imagine": ["profile.md"],
        
        # Progress & Mastery
        "progress": ["progress.md"],
        "progres": ["progress.md"],
        "mastery": ["progress.md"],
        "score": ["progress.md"],
        "completion": ["progress.md"],
        "attempt": ["progress.md"],
        "test": ["tests.md","progress.md"],
        "punctaj": ["progress.md"],
        "încercare": ["progress.md"],
        
        # Classes
        "class": ["classes.md"],
        "group": ["classes.md"],
        "clasa": ["classes.md"],
        "grup": ["classes.md"],
        "classroom": ["classes.md"],
        
        # Courses & Lessons
        "course": ["courses.md"],
        "lesson": ["courses.md"],
        "resource": ["courses.md"],
        "material": ["courses.md"],
        "content": ["courses.md"],
        "curs": ["courses.md"],
        "lectie": ["courses.md"],
        "exercitiu": ["courses.md"],
        "exercise": ["courses.md"],
        "practise": ["courses.md"],
        
        # Permissions & Roles
        "permission": ["permission.md"],
        "role": ["permission.md"],
        "roles": ["permission.md", "general.md"],
        "access": ["permission.md"],
        "permisiune": ["permission.md"],
        "rol": ["permission.md"],
        "acces": ["permission.md"],
        "teacher": ["permission.md", "admin.md"],
        "student": ["permission.md", "auth.md"],
        "admin": ["admin.md", "permission.md"],
        "profesor": ["permission.md", "admin.md"],
        "elev": ["permission.md", "auth.md"],
        
        # Admin Dashboard
        "dashboard": ["admin.md", "pages_layout.md"],
        "admin": ["admin.md"],
        "management": ["admin.md"],
        "user": ["admin.md"],
        "utilizator": ["admin.md"],
        
        # Pages & Layout
        "page": ["pages_layout.md"],
        "layout": ["pages_layout.md"],
        "interface": ["pages_layout.md"],
        "button": ["pages_layout.md"],
        "menu": ["pages_layout.md"],
        "navigation": ["pages_layout.md"],
        "pagina": ["pages_layout.md"],
        "buton": ["pages_layout.md"],
        "meniu": ["pages_layout.md"],

        # Frontend-specific layout and navigation (from imported frontend pages)
        "sidebar": ["page_layout.md"],
        "mobile": ["page_layout.md"],
        "chat": ["page_layout.md"],
        "customer": ["page_layout.md"],
        "ai": ["page_layout.md","tests.md"],
        "generate": ["page_layout.md","tests.md"],
        "editor": ["page_layout.md", "tests.md"],
        "tree": ["page_layout.md","courses.md"],
        "landing": ["page_layout.md"],
        
        # Subscriptions & Payment
        "subscription": ["subscriptions.md"],
        "payment": ["subscriptions.md"],
        "plan": ["subscriptions.md"],
        "pricing": ["subscriptions.md"],
        "abonament": ["subscriptions.md"],
        "plată": ["subscriptions.md"],
        
        # General/Help
        "help": ["general.md"],
        "support": ["general.md"],
        "issue": ["general.md"],
        "problem": ["general.md"],
        "error": ["general.md"],
        "ajutor": ["general.md"],
        "suport": ["general.md"],
        "problemă": ["general.md"],
        "eroare": ["general.md"],

        "mycourses": ["pages_layout.md", "courses.md"],
        "discover": ["pages_layout.md", "courses.md"],
        "enroll": ["courses.md"],
        "enrollment": ["courses.md"],
        "lesson": ["pages_layout.md", "courses.md"],
        "lessonview": ["courses.md"],
        "testrunner": ["tests.md", "pages_layout.md"],
        "grader": ["tests.md"],
        "attempt": ["progress.md", "tests.md"],

            # Teacher-specific pages
        "newcourse": ["pages_layout.md", "courses.md"],
        "editcourse": ["pages_layout.md", "courses.md"],
        "managestudents": ["pages_layout.md", "admin.md"],
        "gradebook": ["pages_layout.md", "admin.md"],
        "testbuilder": ["pages_layout.md", "tests.md"],

            # Admin-specific pages
        "usermanagement": ["admin.md"],
        "classespage": ["admin.md", "classes.md"],
        "organisation": ["admin.md"],

            # Shared shell / navigation
        "sidebar": ["pages_layout.md"],
        "navbar": ["pages_layout.md"],
        "hamburger": ["pages_layout.md"],
        "theme": ["pages_layout.md"],
        "footer": ["pages_layout.md"],
    }

    def __init__(self):
        self.file_cache = {}  # Cache for individual MD file contents
        self.context_cache = {}  # Cache for combined contexts
        # Path to the app context directory relative to this file
        self.base_path = Path(__file__).parent.parent.parent / "data" / "app_context"

    def _load_file(self, filename: str) -> str:
        """Load a single MD file from disk or cache."""
        if filename in self.file_cache:
            return self.file_cache[filename]
        # Try several candidate paths: root app_context and frontend_pages subfolder
        candidates = [self.base_path / filename, self.base_path / "frontend_pages" / filename]
        content = ""

        for filepath in candidates:
            if filepath.exists():
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        content = f.read().strip()
                        # cache by the filename key used by callers
                        self.file_cache[filename] = content
                        return content
                except Exception as exc:
                    logger.warning(f"Failed to load {filename} from {filepath}: {exc}")

        logger.warning(f"File not found in app_context: {filename} (searched: {candidates})")
        return content

    def _extract_keywords(self, text: str) -> list:
        """Extract potential keywords from user input, filtering stopwords."""
        # Convert to lowercase and split into words
        words = re.findall(r"\b\w+\b", text.lower())
        # Filter out common stopwords to focus on meaningful content
        stopwords = {"the", "a", "an", "and", "or", "in", "on", "at", "to", "for", "of", "is", "it", "that", "this", "with", "by", "from", "as", "if", "can", "have", "i", "do", "you", "your", "me", "my", "we", "our", "are", "been", "being", "be"}
        keywords = [w for w in words if w not in stopwords and len(w) > 2]
        return keywords

    def _fuzzy_match_keyword(self, user_keyword: str, target_keyword: str) -> float:
        """Return a match score (0.0-1.0) for fuzzy keyword matching."""
        # Exact match
        if user_keyword == target_keyword:
            return 1.0
        # Substring match (partial word)
        if user_keyword in target_keyword or target_keyword in user_keyword:
            return 0.7
        # Levenshtein-like: penalize by edit distance ratio
        if abs(len(user_keyword) - len(target_keyword)) <= 2:
            common_chars = sum(1 for c in user_keyword if c in target_keyword)
            if common_chars >= len(user_keyword) * 0.6:
                return 0.5
        return 0.0

    def _get_relevant_files(self, user_message: str) -> set:
        """Determine which MD files are relevant based on user message keywords (with fuzzy matching)."""
        keywords = self._extract_keywords(user_message)
        relevant_files = set()

        # Find matching keywords
        for keyword in keywords:
            # Try exact match first
            if keyword in self.KEYWORD_TO_FILES:
                for filename in self.KEYWORD_TO_FILES[keyword]:
                    relevant_files.add(filename)
            else:
                # Try fuzzy match
                best_score = 0.0
                for mapped_keyword, filenames in self.KEYWORD_TO_FILES.items():
                    score = self._fuzzy_match_keyword(keyword, mapped_keyword)
                    if score > best_score:
                        best_score = score
                        if score >= 0.5:
                            for filename in filenames:
                                relevant_files.add(filename)

        # If no specific matches, fallback to general documentation
        if not relevant_files:
            relevant_files.add("general.md")
            logger.debug(f"No keyword matches found for '{user_message}'; using general.md as fallback")
        else:
            logger.debug(f"Selected {len(relevant_files)} relevant files for '{user_message}': {sorted(relevant_files)}")
        return relevant_files

    def get_context_for_message(self, user_message: str, max_chars: int = 3000) -> str:
        """
        Get relevant platform context based on user message.

        This method intelligently selects only the MD files relevant to the user's query
        to optimize context window usage.

        Args:
            user_message: The user's question or statement
            max_chars: Maximum characters to include (default 3000)

        Returns:
            Combined documentation for relevant features only
        """
        cache_key = f"message_{user_message[:50]}"
        if cache_key in self.context_cache:
            return self.context_cache[cache_key]

        relevant_files = self._get_relevant_files(user_message)
        combined_context = "# Platform Features (Relevant to Your Question):\n\n"

        files_loaded = 0
        for filename in sorted(relevant_files):
            content = self._load_file(filename)
            if content:
                section_name = filename.replace(".md", "").replace("_", " ").title()
                formatted_content = self._format_markdown_content(content)
                combined_context += f"\n## {section_name}\n{formatted_content}\n"
                files_loaded += 1

        logger.info(f"Generated context with {files_loaded} relevant documentation files")

        # Truncate intelligently (preserve complete sections)
        combined_context = self._truncate_with_section_preservation(combined_context, max_chars)

        self.context_cache[cache_key] = combined_context
        return combined_context

    def _format_markdown_content(self, content: str) -> str:
            # Student-specific pages
            
        """Format markdown content for better readability in LLM prompts."""
        # Preserve structure but clean up excessive whitespace
        lines = content.split("\n")
        formatted_lines = []
        prev_blank = False
        for line in lines:
            is_blank = not line.strip()
            # Keep maximum one blank line in a row
            if is_blank and prev_blank:
                continue
            formatted_lines.append(line)
            prev_blank = is_blank
        return "\n".join(formatted_lines).strip()

    def _truncate_with_section_preservation(self, text: str, max_chars: int) -> str:
        """Truncate text while preserving complete markdown sections."""
        if len(text) <= max_chars:
            return text

        truncated = text[:max_chars]
        
        # Look for the last complete section (## heading)
        last_section_break = truncated.rfind("\n## ")
        if last_section_break > max_chars * 0.7:  # Only use if it's not too early
            truncated = truncated[:last_section_break]
        else:
            # Fall back to last newline
            last_newline = truncated.rfind("\n")
            if last_newline > 0:
                truncated = truncated[:last_newline]

        return truncated.rstrip() + "\n\n[... more documentation available if needed]"

    def load_all_context(self) -> str:
        """Load and combine all MD files into a single context string (fallback method)."""
        if "combined" in self.context_cache:
            return self.context_cache["combined"]
        combined_context = "# Platform Features and Documentation:\n\n"

        # Discover all .md files under the app_context folder (including frontend_pages)
        md_paths = sorted(self.base_path.rglob("*.md"))

        files_loaded = 0
        for p in md_paths:
            try:
                rel = p.relative_to(self.base_path)
                filename = str(rel).replace("\\", "/")
                with open(p, "r", encoding="utf-8") as f:
                    content = f.read().strip()
                section_name = filename.replace(".md", "").replace("/", " - ").replace("_", " ").title()
                combined_context += f"\n## {section_name}\n{content}\n"
                files_loaded += 1
            except Exception as exc:
                logger.warning(f"Failed to read {p}: {exc}")

        logger.info(f"Loaded all {files_loaded} documentation files from app_context")
        self.context_cache["combined"] = combined_context
        return combined_context

    def get_context_summary(self, max_chars: int = 3000) -> str:
        """
        Get a concise summary of all platform features for the prompt (legacy method).

        Args:
            max_chars: Maximum characters to include

        Returns:
            A truncated summary of platform documentation
        """
        full_context = self.load_all_context()

        if len(full_context) > max_chars:
            summary = full_context[:max_chars]
            last_newline = summary.rfind("\n")
            if last_newline > 0:
                summary = summary[:last_newline]
            return summary + "\n\n[Platform documentation continues - see support team for full details]"

        return full_context

    def clear_cache(self):
        """Clear all caches (useful for testing or after documentation updates)."""
        self.file_cache.clear()
        self.context_cache.clear()
        logger.info("Platform context cache cleared")


