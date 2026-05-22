import ast
from pathlib import Path

class CodeParser:
    def parse_file(self, file_path):
        """Parse Python file and extract functions/classes with line numbers"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            tree = ast.parse(content, filename=str(file_path))
            return self._extract_elements(tree, content, file_path)
        except (SyntaxError, UnicodeDecodeError, Exception) as e:
            print(f"⚠️  Skipping {file_path}: {e}")
            return None
    
    def _extract_elements(self, tree, content, file_path):
        """Extract functions and classes with their code"""
        lines = content.split('\n')
        elements = []
        
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                start_line = node.lineno
                end_line = node.end_lineno or start_line
                code = '\n'.join(lines[start_line-1:end_line])
                
                elements.append({
                    'type': 'function' if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) else 'class',
                    'name': node.name,
                    'start_line': start_line,
                    'end_line': end_line,
                    'code': code,
                    'file_path': str(file_path)
                })
        
        return elements if elements else None
