"""Code parser utility for extracting code blocks from LLM markdown output."""

import re
import ast
import logging
from typing import List, Dict, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class CodeBlock:
    """Represents a code block extracted from markdown."""
    content: str
    file_path: Optional[Path]
    language: str = "python"
    line_number: int = 0
    
    @property
    def is_test(self) -> bool:
        """Check if this is a test file."""
        if self.file_path:
            path_str = str(self.file_path)
            return "test_" in self.file_path.name or "/tests/" in path_str or "/test/" in path_str
        return "test_" in self.content[:100].lower()
    
    @property
    def is_valid_python(self) -> bool:
        """Validate Python syntax."""
        if self.language != "python":
            return True  # Skip Python validation for non-Python files
        try:
            ast.parse(self.content)
            return True
        except SyntaxError:
            return False
    
    @property
    def extension(self) -> str:
        """Get file extension based on language."""
        if self.file_path:
            return self.file_path.suffix
        
        ext_map = {
            "python": ".py",
            "typescript": ".ts",
            "javascript": ".js",
            "java": ".java",
        }
        return ext_map.get(self.language, ".txt")


class CodeBlockParser:
    """
    Parser for extracting code blocks from LLM markdown output.
    
    Supports multiple languages and formats:
    - Comment-based: # filename.py, // filename.ts
    - Explicit marker: FILE: path/to/file.py
    - Section headers: ## Module Name
    - Multiple languages: python, typescript, javascript, java
    """
    
    def __init__(self, language: str = "python"):
        """Initialize the parser.
        
        Args:
            language: Target programming language (python, node, java)
        """
        self.logger = logging.getLogger(f"{__name__}.CodeBlockParser")
        self.language = language
        self._set_language_patterns()
    
    def _set_language_patterns(self):
        """Set language-specific patterns for parsing."""
        # Map language keys to code block identifiers and extensions
        self.lang_map = {
            "python": {
                "code_block_langs": ["python"],
                "extensions": [".py"],
                "comment_prefix": "#"
            },
            "node": {
                "code_block_langs": ["typescript", "javascript", "json"],
                "extensions": [".ts", ".js", ".json"],
                "comment_prefix": "//"
            },
            "java": {
                "code_block_langs": ["java", "gradle"],
                "extensions": [".java", ".gradle"],
                "comment_prefix": "//"
            }
        }
    
    def parse(self, markdown_text: str) -> List[CodeBlock]:
        """
        Parse markdown text and extract code blocks.
        
        Args:
            markdown_text: Markdown-formatted text with code blocks
            
        Returns:
            List of CodeBlock objects
        """
        self.logger.info(f"Parsing markdown text for code blocks (language: {self.language})")
        
        code_blocks = []
        
        # Get language-specific patterns
        lang_config = self.lang_map.get(self.language, self.lang_map["python"])
        code_block_langs = lang_config["code_block_langs"]
        
        # Build pattern for all supported code block types
        lang_patterns = "|".join(code_block_langs)
        pattern = rf'```(?:{lang_patterns})\n(.*?)```'
        matches = re.finditer(pattern, markdown_text, re.DOTALL)
        
        for match in matches:
            code_content = match.group(1).strip()
            line_number = markdown_text[:match.start()].count('\n')
            
            # Get context before the code block (for file path detection)
            context_start = max(0, match.start() - 200)
            context = markdown_text[context_start:match.start()]
            
            # Detect language from code block marker
            block_lang = self._detect_block_language(context, match.group(0))
            
            # Detect file path
            file_path = self._detect_file_path(code_content, context, block_lang)
            
            block = CodeBlock(
                content=code_content,
                file_path=file_path,
                language=block_lang,
                line_number=line_number
            )
            
            code_blocks.append(block)
            self.logger.debug(f"Extracted code block: {file_path or 'unknown'} ({block_lang})")
        
        self.logger.info(f"Extracted {len(code_blocks)} code blocks")
        return code_blocks
    
    def _detect_block_language(self, context: str, code_block: str) -> str:
        """Detect the language of a code block."""
        # Check the code fence marker
        if "```typescript" in code_block or "```ts" in code_block:
            return "typescript"
        elif "```javascript" in code_block or "```js" in code_block:
            return "javascript"
        elif "```java" in code_block:
            return "java"
        elif "```json" in code_block:
            return "json"
        elif "```gradle" in code_block:
            return "gradle"
        elif "```python" in code_block:
            return "python"
        
        # Default to the parser's language
        return self.language
    
    def _detect_file_path(self, code_content: str, context: str, lang: str) -> Optional[Path]:
        """
        Detect file path from code content or context.
        
        Args:
            code_content: The code itself
            context: Text before the code block
            lang: Language of the code block
            
        Returns:
            Path object or None
        """
        # Pattern 1: Explicit FILE: marker in context (any extension)
        file_marker = re.search(r'FILE:\s*([^\n]+\.\w+)', context, re.IGNORECASE)
        if file_marker:
            return Path(file_marker.group(1).strip())
        
        # Get language config
        lang_config = self.lang_map.get(self.language, self.lang_map["python"])
        comment_prefix = lang_config["comment_prefix"]
        extensions = lang_config["extensions"]
        
        # Pattern 2: Comment at start of code
        first_line = code_content.split('\n')[0].strip()
        for ext in extensions:
            if first_line.startswith(comment_prefix) and ext in first_line:
                # Extract filename from comment
                filename = re.search(rf'{re.escape(comment_prefix)}\s*([^\s]+{re.escape(ext)})', first_line)
                if filename:
                    return Path(filename.group(1).strip())
        
        # Pattern 3: Infer from class/function names
        inferred_path = self._infer_from_content(code_content, lang)
        if inferred_path:
            return inferred_path
        
        # Pattern 4: Check context for section headers
        section = re.search(r'##\s+(.+?)(?:\n|Module|Class)', context, re.IGNORECASE)
        if section:
            name = section.group(1).strip().lower()
            name = re.sub(r'[^\w\s]', '', name)
            name = name.replace(' ', '_')
            # Use appropriate extension
            ext = extensions[0] if extensions else ".txt"
            return Path(f"{name}{ext}")
        
        return None
    
    def _infer_from_content(self, code: str, lang: str) -> Optional[Path]:
        """
        Infer file path from code content (class names, function names, etc.).
        
        Args:
            code: Code content
            lang: Programming language
            
        Returns:
            Inferred Path or None
        """
        if lang == "python":
            return self._infer_python_path(code)
        elif lang in ["typescript", "javascript"]:
            return self._infer_node_path(code, lang)
        elif lang == "java":
            return self._infer_java_path(code)
        elif lang == "json":
            if '"name"' in code and '"version"' in code:
                return Path("package.json")
        elif lang == "gradle":
            return Path("build.gradle")
        
        return None
    
    def _infer_python_path(self, code: str) -> Optional[Path]:
        """Infer path for Python code."""
        # Check if it's a test file
        if 'import pytest' in code or 'def test_' in code or 'class Test' in code:
            # Try to extract test subject from test functions
            test_match = re.search(r'def test_(\w+)', code)
            if test_match:
                return Path(f"tests/test_{test_match.group(1)}.py")
            
            test_class = re.search(r'class Test(\w+)', code)
            if test_class:
                return Path(f"tests/test_{self._to_snake_case(test_class.group(1))}.py")
            
            return Path("tests/test_module.py")
        
        # Try to extract main class name
        class_match = re.search(r'class (\w+)', code)
        if class_match:
            class_name = class_match.group(1)
            filename = self._to_snake_case(class_name)
            
            # Categorize by common patterns
            if 'Management' in class_name or 'Service' in class_name:
                return Path(f"src/services/{filename}.py")
            elif 'Model' in class_name or class_name.istitle():
                return Path(f"src/models/{filename}.py")
            else:
                return Path(f"src/{filename}.py")
        
        # Try to extract main function name
        func_match = re.search(r'def (\w+)', code)
        if func_match:
            func_name = func_match.group(1)
            if func_name not in ['__init__', '__str__', '__repr__']:
                return Path(f"src/{func_name}.py")
        
        return None
    
    def _infer_node_path(self, code: str, lang: str) -> Optional[Path]:
        """Infer path for Node.js/TypeScript code."""
        ext = ".ts" if lang == "typescript" else ".js"
        
        # Check for test files
        if 'describe(' in code or 'test(' in code or 'it(' in code:
            # Jest test file
            class_match = re.search(r'describe\([\'"](\w+)', code)
            if class_match:
                name = self._to_kebab_case(class_match.group(1))
                return Path(f"tests/{name}.test{ext}")
            return Path(f"tests/module.test{ext}")
        
        # Look for class exports
        class_match = re.search(r'(?:export\s+)?class\s+(\w+)', code)
        if class_match:
            class_name = class_match.group(1)
            filename = self._to_kebab_case(class_name)
            
            if 'Service' in class_name or 'Manager' in class_name:
                return Path(f"src/services/{filename}{ext}")
            elif 'Model' in class_name or 'Entity' in class_name:
                return Path(f"src/models/{filename}{ext}")
            else:
                return Path(f"src/{filename}{ext}")
        
        # Look for function exports
        func_match = re.search(r'export\s+(?:function|const)\s+(\w+)', code)
        if func_match:
            func_name = func_match.group(1)
            return Path(f"src/{self._to_kebab_case(func_name)}{ext}")
        
        return None
    
    def _infer_java_path(self, code: str) -> Optional[Path]:
        """Infer path for Java code."""
        # Extract package name
        package_match = re.search(r'package\s+([\w.]+);', code)
        package_path = ""
        if package_match:
            package_path = package_match.group(1).replace('.', '/')
        
        # Extract class name
        class_match = re.search(r'(?:public\s+)?class\s+(\w+)', code)
        if not class_match:
            return None
        
        class_name = class_match.group(1)
        
        # Determine if test or main
        if 'Test' in class_name or '@Test' in code or 'import org.junit' in code:
            base_path = "src/test/java"
        else:
            base_path = "src/main/java"
        
        if package_path:
            return Path(f"{base_path}/{package_path}/{class_name}.java")
        else:
            return Path(f"{base_path}/{class_name}.java")
    
    def _to_kebab_case(self, name: str) -> str:
        """Convert CamelCase to kebab-case."""
        name = re.sub('(.)([A-Z][a-z]+)', r'\1-\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1-\2', name).lower()
    
    def _to_snake_case(self, name: str) -> str:
        """Convert CamelCase to snake_case."""
        name = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', name).lower()
    
    def organize_by_directory(self, code_blocks: List[CodeBlock]) -> Dict[Path, List[CodeBlock]]:
        """
        Organize code blocks into directory structure.
        
        Args:
            code_blocks: List of CodeBlock objects
            
        Returns:
            Dictionary mapping directory paths to code blocks
        """
        organized = {}
        
        for block in code_blocks:
            if not block.file_path:
                # Assign default path based on content
                if block.is_test:
                    block.file_path = Path("tests/test_module.py")
                else:
                    block.file_path = Path("src/module.py")
            
            directory = block.file_path.parent
            if directory not in organized:
                organized[directory] = []
            organized[directory].append(block)
        
        self.logger.info(f"Organized into {len(organized)} directories")
        return organized
    
    def validate_blocks(self, code_blocks: List[CodeBlock]) -> Tuple[List[CodeBlock], List[CodeBlock]]:
        """
        Validate code blocks for Python syntax.
        
        Args:
            code_blocks: List of CodeBlock objects
            
        Returns:
            Tuple of (valid_blocks, invalid_blocks)
        """
        valid = []
        invalid = []
        
        for block in code_blocks:
            if block.is_valid_python:
                valid.append(block)
                self.logger.debug(f"Valid: {block.file_path}")
            else:
                invalid.append(block)
                self.logger.warning(f"Invalid Python syntax: {block.file_path}")
        
        self.logger.info(f"Validation: {len(valid)} valid, {len(invalid)} invalid")
        return valid, invalid


if __name__ == "__main__":
    # Test the parser
    test_markdown = """
Here's the member management module:

FILE: src/services/member_management.py
```python
from typing import Dict, Optional

class Member:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

class MemberManagement:
    def __init__(self):
        self.members: Dict[int, Member] = {}
    
    def add_member(self, id: int, name: str) -> None:
        self.members[id] = Member(id, name)
```

And here's the test:

```python
# test_member_management.py
import pytest
from src.services.member_management import Member

def test_member_creation():
    member = Member(1, "John")
    assert member.name == "John"
```
"""
    
    parser = CodeBlockParser()
    blocks = parser.parse(test_markdown)
    
    print(f"\nExtracted {len(blocks)} code blocks:\n")
    for block in blocks:
        print(f"   {block.file_path}")
        print(f"     Valid: {block.is_valid_python}")
        print(f"     Test: {block.is_test}")
        print()

