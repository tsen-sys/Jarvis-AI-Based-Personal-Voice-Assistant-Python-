# agents/validator.py

class ValidationError(Exception):
    pass


def validate_python_code(code: str):
    """
    Validate Python code by compiling it.
    This allows FastAPI, JSON, dicts, etc.
    """

    try:
        compile(code, "<generated_code>", "exec")
    except SyntaxError as e:
        raise ValidationError(f"Syntax error: {e}")
    except Exception as e:
        raise ValidationError(f"Validation error: {e}")
