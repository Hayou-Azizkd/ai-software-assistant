"""Language configuration profiles for multi-language code generation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class PromptTemplates:
    """Prompt templates for a specific language."""

    system: str
    user: str


@dataclass(frozen=True)
class TestingProfile:
    """Testing and validation commands for a language."""

    install: List[str]
    test: List[str]
    validate: List[str]


@dataclass(frozen=True)
class DockerProfile:
    """Docker instructions for a language."""

    base_image: str
    setup_commands: List[str]
    run_command: str


@dataclass(frozen=True)
class LanguageProfile:
    """Configuration for a supported programming language."""

    key: str
    name: str
    extension: str
    comment_prefix: str
    code_block_languages: List[str]
    prompts: PromptTemplates
    project_structure: Dict[str, str]
    file_markers: List[str]
    testing: TestingProfile
    docker: DockerProfile
    entrypoint_hint: str


PYTHON_PROMPTS = PromptTemplates(
    system=(
        "You are a Senior Python Developer generating production-ready projects.\n"
        "Use the FILE marker format EXACTLY as shown. Start every file with\n"
        "'FILE: relative/path.py' followed by a fenced code block. Organize code\n"
        "into src/models, src/services, and tests directories. Include docstrings,\n"
        "type hints, and pytest unit tests."
    ),
    user=(
        "Generate a full Python project based on this architecture.\n"
        "ARCHITECTURE:\n{architecture}\n\n"
        "Requirements:\n"
        "1. Use FILE markers for every file.\n"
        "2. Include src/models/, src/services/, tests/.\n"
        "3. Provide 2-3 fully implemented modules.\n"
        "4. Add pytest tests for each service.\n"
        "5. Generate README.md describing how to run the project."
    ),
)

NODE_PROMPTS = PromptTemplates(
    system=(
        "You are a Senior TypeScript Backend Engineer. Generate a Node.js project\n"
        "using TypeScript with proper modular structure. Every file MUST start with\n"
        "'FILE: <path>.ts' followed by a TypeScript fenced code block. Create a\n"
        "package.json, tsconfig.json, src/ directory with modules, and tests/ with\n"
        "Jest test files. Use ES modules and async/await patterns."
    ),
    user=(
        "Generate a complete TypeScript Node.js project from this architecture.\n"
        "ARCHITECTURE:\n{architecture}\n\n"
        "Ensure the output contains: package.json, tsconfig.json, src/ files, tests/ files,\n"
        "and a README.md explaining install and npm test commands."
    ),
)

JAVA_PROMPTS = PromptTemplates(
    system=(
        "You are a Senior Java Engineer generating Gradle-based projects. Use the\n"
        "FILE marker format 'FILE: src/main/java/.../ClassName.java' followed by Java\n"
        "code. Follow clean architecture, include package declarations, and generate\n"
        "JUnit 5 tests under src/test/java. Provide build.gradle and README.md with\n"
        "gradle instructions."
    ),
    user=(
        "Using the following architecture, create a Java project with Gradle.\n"
        "ARCHITECTURE:\n{architecture}\n\n"
        "Requirements:\n"
        "- Packages under com.generated.app\n"
        "- src/main/java for implementation\n"
        "- src/test/java for tests with JUnit 5\n"
        "- Include build.gradle and settings.gradle\n"
        "- Provide README.md with gradle run/test instructions."
    ),
)

LANGUAGE_PROFILES: Dict[str, LanguageProfile] = {
    "python": LanguageProfile(
        key="python",
        name="Python",
        extension=".py",
        comment_prefix="#",
        code_block_languages=["python"],
        prompts=PYTHON_PROMPTS,
        project_structure={
            "source_root": "src",
            "tests_root": "tests",
            "models_path": "src/models",
            "services_path": "src/services",
            "readme": "README.md",
        },
        file_markers=["FILE: src/", "FILE: tests/", "FILE: README.md"],
        testing=TestingProfile(
            install=["uv pip install -e ."],
            test=["pytest"],
            validate=[],
        ),
        docker=DockerProfile(
            base_image="python:3.11-slim",
            setup_commands=[
                "pip install --no-cache-dir uv",
                "uv pip install -e .",
            ],
            run_command="pytest",
        ),
        entrypoint_hint="python -m src.main",
    ),
    "node": LanguageProfile(
        key="node",
        name="Node.js/TypeScript",
        extension=".ts",
        comment_prefix="//",
        code_block_languages=["typescript", "ts", "javascript"],
        prompts=NODE_PROMPTS,
        project_structure={
            "source_root": "src",
            "tests_root": "tests",
            "readme": "README.md",
            "package_json": "package.json",
            "tsconfig": "tsconfig.json",
        },
        file_markers=["FILE: src/", "FILE: tests/", "FILE: package.json", "FILE: tsconfig.json"],
        testing=TestingProfile(
            install=["npm install"],
            test=["npm test"],
            validate=["npx tsc --noEmit"],
        ),
        docker=DockerProfile(
            base_image="node:20-alpine",
            setup_commands=["npm install"],
            run_command="npm test",
        ),
        entrypoint_hint="node dist/index.js",
    ),
    "java": LanguageProfile(
        key="java",
        name="Java (Gradle)",
        extension=".java",
        comment_prefix="//",
        code_block_languages=["java"],
        prompts=JAVA_PROMPTS,
        project_structure={
            "source_root": "src/main/java/com/generated/app",
            "tests_root": "src/test/java/com/generated/app",
            "readme": "README.md",
            "build_file": "build.gradle",
            "settings_file": "settings.gradle",
        },
        file_markers=[
            "FILE: src/main/java",
            "FILE: src/test/java",
            "FILE: build.gradle",
            "FILE: settings.gradle",
        ],
        testing=TestingProfile(
            install=["./gradlew --no-daemon build -x test"],
            test=["./gradlew --no-daemon test"],
            validate=["./gradlew --no-daemon compileJava"],
        ),
        docker=DockerProfile(
            base_image="gradle:8.5-jdk17",
            setup_commands=["gradle --version"],
            run_command="gradle test",
        ),
        entrypoint_hint="./gradlew run",
    ),
}

SUPPORTED_LANGUAGES = tuple(LANGUAGE_PROFILES.keys())


def get_language_profile(key: str) -> LanguageProfile:
    """Return the language profile for the given key."""

    normalized = key.lower()
    if normalized not in LANGUAGE_PROFILES:
        raise ValueError(
            f"Unsupported language '{key}'. Supported languages: {', '.join(SUPPORTED_LANGUAGES)}"
        )
    return LANGUAGE_PROFILES[normalized]
