"""Atomically refresh Apple programs and Metal shaders for one source release."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from refresh_programs import refresh as refresh_programs
from refresh_shaders import refresh as refresh_shaders


def refresh():
    # Program refresh deliberately stops before source validation/publication:
    # its reused shader payload may target the previous source revision.
    refresh_programs(defer_final_validation=True)
    # Shader refresh consumes those private stages, then performs the ordinary
    # current-source validation and publishes both platforms only at the end.
    refresh_shaders(reuse_staged_programs=True)


if __name__ == '__main__':
    refresh()
