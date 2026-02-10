"""Repository entrypoint for running the CLI."""

from src.cli import main as cli_main


def main() -> None:
    """Run the CLI from the repo root."""
    cli_main()


if __name__ == "__main__":
    main()
