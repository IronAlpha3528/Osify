from rich import print as rprint

def print_s(message):
    rprint(f"[green]{message}[/green]")

def print_e(message):
    rprint(f"[bold red]{message}[/bold red]")