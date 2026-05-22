import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import os
from dotenv import load_dotenv
from agent.pipeline import ReviewPipeline

def main():
    load_dotenv()
    
    # CLI mode
    repo_url = input("Enter GitHub repo URL: ")
    
    pipeline = ReviewPipeline()
    print("🚀 Starting code review...")
    
    comments = pipeline.run(repo_url, lambda msg: print(f"  {msg}"))
    pipeline.cleanup()
    
    print(f"\n✅ Review complete! Found {len(comments)} issues")
    
    # Display summary
    if comments:
        print("\n📊 Summary:")
        severities = {}
        for c in comments:
            severities[c['severity']] = severities.get(c['severity'], 0) + 1
        for sev, count in severities.items():
            print(f"  {sev}: {count}")

if __name__ == "__main__":
    main()
