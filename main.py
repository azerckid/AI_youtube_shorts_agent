from youtube_shorts_maker.agent import shorts_producer_agent
from rich.console import Console

console = Console()


def main():
    console.print("[bold green]YouTube Shorts Maker Agent[/bold green]")
    console.print("Type 'exit' to quit")

    while True:
        user_input = console.input("[bold blue]You:[/bold blue] ")
        if user_input.lower() == "exit":
            break

        response = shorts_producer_agent.run(user_input)
        console.print(f"[bold green]Agent:[/bold green] {response.content}")


if __name__ == "__main__":
    main()
