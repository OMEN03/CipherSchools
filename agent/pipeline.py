import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from agent.ingestion import GitHubIngestion
from agent.parser import CodeParser
from agent.reviewer import CodeReviewer
from utils.helpers import chunk_elements

class ReviewPipeline:
    def __init__(self, groq_api_key=None):
        self.ingestion = GitHubIngestion()
        self.parser = CodeParser()
        self.reviewer = CodeReviewer(groq_api_key)
    
    def run(self, repo_url, progress_callback=None):
        """Execute full pipeline: clone → parse → review"""
        all_comments = []
        
        # Step 1: Clone repo
        if progress_callback:
            progress_callback("Cloning repository...")
        repo_path = self.ingestion.clone_repo(repo_url)
        
        # Step 2: Get Python files
        py_files = self.ingestion.get_python_files(repo_path)
        if progress_callback:
            progress_callback(f"Found {len(py_files)} Python files")
        
        # Step 3: Parse and review
        for idx, file_path in enumerate(py_files):
            if progress_callback:
                progress_callback(f"Reviewing {file_path.name} ({idx+1}/{len(py_files)})")
            
            elements = self.parser.parse_file(file_path)
            if not elements:
                continue
            
            # Chunk large files
            chunked = chunk_elements(elements, max_lines=100)
            
            for element in chunked:
                result = self.reviewer.review_code(element)
                all_comments.extend(result.get("comments", []))
        
        return all_comments
    
    def cleanup(self):
        """Clean up temporary files"""
        self.ingestion.cleanup()
