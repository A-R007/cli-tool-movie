from rich.console import Console
import typer

console = Console()

def select_from_list(prompt_text, options):
    """Display a numbered list and let user select an option."""
    console.print(f"[cyan]{prompt_text}[/cyan]")
    for i, opt in enumerate(options, 1):
        console.print(f"{i}. {opt['name']}")
    
    while True:
        try:
            choice = int(input("Select option: "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            else:
                console.print(f"[red]Please enter a number between 1 and {len(options)}[/red]")
        except ValueError:
            console.print("[red]Invalid input! Please enter a number.[/red]")
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
            raise typer.Exit()
