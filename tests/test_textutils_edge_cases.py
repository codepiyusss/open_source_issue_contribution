from fixit.textutils import is_palindrome

def test_palindrome_edge_cases():
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("ab")
    assert is_palindrome("12321")
