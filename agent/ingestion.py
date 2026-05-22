import os
import shutil
from git import Repo
from pathlib import Path

class GitHubIngestion:
    def __init__(self, clone_dir="./temp_repos"):
        self.clone_dir = Path(clone_dir)
        self.clone_dir.mkdir(exist_ok=True)
    
    def clone_repo(self, repo_url):
        """Clone GitHub repo and return local path"""
        repo_name = repo_url.rstrip('/').split('/')[-1].replace('.git', '')
        local_path = self.clone_dir / repo_name
        
        if local_path.exists():
            shutil.rmtree(local_path)
        
        Repo.clone_from(repo_url, local_path)
        return local_path
    
    def get_python_files(self, repo_path):
        """Return list of all .py files in repo"""
        return list(Path(repo_path).rglob("*.py"))
    
    def cleanup(self):
        """Remove cloned repos"""
        if self.clone_dir.exists():
            shutil.rmtree(self.clone_dir)
