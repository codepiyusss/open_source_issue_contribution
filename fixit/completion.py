"""Shell completion script generation for the fixit command."""

from collections.abc import Sequence


def bash_completion_script(command_names: Sequence[str]) -> str:
    """Return a bash script that completes the given command names for `fixit`.

    Usage in bash: `eval "$(fixit completion bash)"`.
    """
    words = " ".join(sorted(command_names))
    return f"complete -W '{words}' fixit\n"
