"""Main script for running individual PoCs."""

import argparse
import sys
from pathlib import Path

from src.orchestrator.coordinator import OrchestratorAgent
from src.utils.logging_config import setup_logging


def main():
    """Main entry point for PoC execution."""
    parser = argparse.ArgumentParser(description="Run AI-Agent PoCs")
    parser.add_argument("--poc", type=int, required=True, choices=[1, 2, 3, 4, 5],
                        help="PoC number to run (1-5)")
    parser.add_argument("--input", type=str, required=True,
                        help="Input file path")
    parser.add_argument("--output", type=str, required=True,
                        help="Output directory path")
    parser.add_argument("--language", type=str, default="python",
                        choices=["python", "node", "java"],
                        help="Target programming language (default: python)")
    parser.add_argument("--skip-tests", action="store_true",
                        help="Skip test execution (still generates test files)")
    
    args = parser.parse_args()
    
    # Setup logging
    log_file = f"logs/poc{args.poc}_execution.log"
    logger = setup_logging(log_file=log_file)
    
    logger.info(f"Starting PoC #{args.poc}")
    logger.info(f"Input: {args.input}")
    logger.info(f"Output: {args.output}")
    
    # Initialize orchestrator
    orchestrator = OrchestratorAgent()
    
    # Read input
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error(f"Input file not found: {input_path}")
        print(f"ERROR: Input file not found: {input_path}")
        sys.exit(1)
    
    input_content = input_path.read_text(encoding='utf-8')
    output_dir = Path(args.output)
    
    try:
        if args.poc == 1:
            # Requirements Engineering
            logger.info("Running Requirements Engineer Agent")
            result = orchestrator.requirements_agent.execute(input_content)
            output_file = output_dir / "requirements.md"
            orchestrator.requirements_agent.write_output(result, output_file)
            print(f"Requirements generated: {output_file}")
            
        elif args.poc == 2:
            # Architecture Design
            logger.info("Running Architecture Designer Agent")
            result = orchestrator.architecture_agent.execute(input_content)
            output_file = output_dir / "architecture.md"
            orchestrator.architecture_agent.write_output(result, output_file)
            print(f"Architecture generated: {output_file}")
            
        elif args.poc == 3:
            # Code Generation
            logger.info(f"Running Code Engineer Agent (language: {args.language})")
            result = orchestrator.code_agent.execute(input_content, language=args.language)
            orchestrator.code_agent.write_output(result, output_dir, skip_tests=args.skip_tests)
            print(f"{args.language.capitalize()} code generated: {output_dir}")
            
        elif args.poc == 4:
            # DevOps Configuration
            logger.info(f"Running DevOps Agent (language: {args.language})")
            result = orchestrator.devops_agent.execute(input_content, language=args.language)
            orchestrator.devops_agent.write_output(result, output_dir)
            print(f"Deployment configs generated: {output_dir}")
            
        elif args.poc == 5:
            # End-to-End Workflow
            logger.info(f"Running Full Orchestrated Workflow (language: {args.language})")
            artifacts = orchestrator.execute_full_workflow(input_content, output_dir, language=args.language, skip_tests=args.skip_tests)
            print(f"Full workflow complete ({args.language})!")
            print(f"  - Requirements: {artifacts['requirements']}")
            print(f"  - Architecture: {artifacts['architecture']}")
            print(f"  - Code: {artifacts['code']}")
            print(f"  - Deployment: {artifacts['deployment']}")
        
        logger.info(f"PoC #{args.poc} completed successfully")
        print(f"\nPoC #{args.poc} completed successfully!")
        
    except Exception as e:
        logger.error(f"PoC #{args.poc} failed: {e}", exc_info=True)
        print(f"\nPoC #{args.poc} failed: {e}")
        print(f"Check logs at: {log_file}")
        sys.exit(1)


if __name__ == "__main__":
    main()

