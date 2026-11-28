import ast

def analyze_python(code: str) -> dict:
    """Run safe, local static checks. Submitted code is parsed, never executed."""
    findings = []
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return {
            "syntax_valid": False,
            "syntax_error": f"Line {exc.lineno or '?'}: {exc.msg}",
            "functions": 0,
            "classes": 0,
            "imports": [],
            "findings": ["Fix the syntax error before requesting an AI review."]
        }

    functions = sum(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) for node in ast.walk(tree))
    classes = sum(isinstance(node, ast.ClassDef) for node in ast.walk(tree))
    imports = sorted({
        node.names[0].name.split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom)) and node.names
    })

    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            findings.append(f"Line {node.lineno}: broad 'except:' catches every exception; catch specific exceptions.")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "eval":
            findings.append(f"Line {node.lineno}: eval() can execute arbitrary expressions; avoid it with untrusted input.")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "exec":
            findings.append(f"Line {node.lineno}: exec() executes dynamic code; avoid it with untrusted input.")
        if isinstance(node, ast.Name) and node.id == "password":
            findings.append(f"Line {node.lineno}: check that credentials are not hard-coded.")

    if not findings:
        findings.append("No basic static-check warnings found. This does not prove the code is bug-free.")

    return {
        "syntax_valid": True,
        "syntax_error": None,
        "functions": functions,
        "classes": classes,
        "imports": imports,
        "findings": findings
    }
