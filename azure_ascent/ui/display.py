"""
Terminal UI using Rich library.

The interface through which the Witness observes.
"""

from rich.console import Console
from rich.panel import Panel
from rich.layout import Layout
from rich.table import Table
from rich.text import Text
from rich.progress import Progress, BarColumn, TextColumn
from rich import box
from typing import Dict, Any, List


class ChronicleDisplay:
    """The Chronicle Screen - dual lens viewing of the simulation."""

    def __init__(self):
        self.console = Console()

    def show_banner(self):
        """Display opening banner."""
        banner = """
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║           THE AZURE ASCENT: FRACTURED SKIES                   ║
║                                                               ║
║              A Machine for Wonder                             ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
        """
        self.console.print(banner, style="bold cyan")
        self.console.print("\n[dim]You are the Witness. The world remembers.[/dim]\n")

    def show_world_status(self, status: Dict[str, Any]):
        """Display current world status."""
        world = status["world"]

        # Create layout
        layout = Layout()
        layout.split_row(
            Layout(name="left"),
            Layout(name="right")
        )

        # Left panel - World State
        world_table = Table(title="World State", box=box.ROUNDED, title_style="bold cyan")
        world_table.add_column("Metric", style="cyan")
        world_table.add_column("Value", style="white")

        world_table.add_row("Settlement", world["name"])
        world_table.add_row("Year", str(world["year"]))
        world_table.add_row("Season", world["season"].title())
        world_table.add_row("Day", str(world["day"]))
        world_table.add_row("Population", str(status["population"]))
        world_table.add_row("Cultural Path", world["cultural_tendency"].title())

        # Right panel - Alignment Meters
        alignment_panel = self._create_alignment_panel(
            world["tech_resonance"],
            world["soul_coherence"]
        )

        layout["left"].update(Panel(world_table, border_style="cyan"))
        layout["right"].update(alignment_panel)

        self.console.print(layout)

        # Resources
        self._show_resources(world["resources"])

    def _create_alignment_panel(self, tech: float, soul: float) -> Panel:
        """Create visual representation of cultural alignment."""
        tech_bar = self._create_bar("Tech Resonance", tech, "blue")
        soul_bar = self._create_bar("Soul Coherence", soul, "magenta")

        content = f"{tech_bar}\n\n{soul_bar}"

        return Panel(
            content,
            title="Cultural Alignment",
            border_style="cyan",
            box=box.ROUNDED
        )

    def _create_bar(self, label: str, value: float, color: str) -> str:
        """Create a visual bar for a metric."""
        bar_length = 30
        filled = int(value * bar_length)
        bar = "█" * filled + "░" * (bar_length - filled)

        return f"[{color}]{label}[/{color}]\n[{color}]{bar}[/{color}] {value:.0%}"

    def _show_resources(self, resources: Dict[str, float]):
        """Display resource pools."""
        resource_table = Table(title="Resources", box=box.SIMPLE, title_style="bold yellow")
        resource_table.add_column("Resource", style="yellow")
        resource_table.add_column("Amount", style="white", justify="right")

        for resource, amount in resources.items():
            resource_table.add_row(resource.title(), f"{amount:.1f}")

        self.console.print("\n", resource_table)

    def show_agents(self, agents: List[Dict[str, Any]]):
        """Display agent information."""
        agent_table = Table(title="Agents", box=box.ROUNDED, title_style="bold green")
        agent_table.add_column("Name", style="green")
        agent_table.add_column("Role", style="white")
        agent_table.add_column("Dominant Path", style="cyan")

        for agent in agents:
            alignment = agent.get("alignment", {})
            dominant = alignment.get("dominant", "unknown")
            agent_table.add_row(
                agent["name"],
                agent["role"],
                dominant.title()
            )

        self.console.print("\n", agent_table)

    def show_chronicle_entry(self, event: Dict[str, Any], engineer_narration: str,
                            oracle_narration: str):
        """Display a chronicle entry with dual lens."""
        self.console.print("\n" + "─" * 70)

        # Event title
        title = event.get("title", "Untitled Event")
        event_type = event.get("event_type", event.get("type", "event"))

        color = {
            "wonder": "magenta",
            "crisis": "red",
            "seasonal": "yellow",
            "emergent": "cyan"
        }.get(event_type, "white")

        self.console.print(f"\n[bold {color}]⦿ {title.upper()}[/bold {color}]")

        # Engineer lens
        engineer_panel = Panel(
            engineer_narration,
            title="[bold blue]Engineer Lens[/bold blue]",
            border_style="blue",
            box=box.ROUNDED
        )
        self.console.print("\n", engineer_panel)

        # Oracle lens
        oracle_panel = Panel(
            oracle_narration,
            title="[bold magenta]Oracle Lens[/bold magenta]",
            border_style="magenta",
            box=box.ROUNDED
        )
        self.console.print(oracle_panel)

        self.console.print("─" * 70 + "\n")

    def show_culture(self, culture: Dict[str, Any]):
        """Display cultural beliefs and rituals."""
        # Beliefs
        if culture.get("beliefs"):
            belief_table = Table(title="Beliefs", box=box.ROUNDED, title_style="bold magenta")
            belief_table.add_column("Statement", style="white")
            belief_table.add_column("Strength", style="cyan", justify="right")
            belief_table.add_column("Origin", style="dim", justify="right")

            for belief in culture["beliefs"][:5]:
                belief_table.add_row(
                    belief["statement"],
                    f"{belief['strength']:.0%}",
                    f"Year {belief['origin_year']}"
                )

            self.console.print("\n", belief_table)

        # Rituals
        if culture.get("rituals"):
            ritual_table = Table(title="Rituals", box=box.ROUNDED, title_style="bold yellow")
            ritual_table.add_column("Name", style="yellow")
            ritual_table.add_column("Description", style="white")
            ritual_table.add_column("Frequency", style="dim")

            for ritual in culture["rituals"]:
                ritual_table.add_row(
                    ritual["name"],
                    ritual["description"],
                    ritual["frequency"].title()
                )

            self.console.print("\n", ritual_table)

    def show_question_answer(self, question: str, answer: str):
        """Display Witness question and Echo response."""
        self.console.print(f"\n[bold cyan]⦿ Witness:[/bold cyan] [italic]{question}[/italic]")

        answer_panel = Panel(
            answer,
            title="[bold magenta]The Echo Responds[/bold magenta]",
            border_style="magenta",
            box=box.DOUBLE
        )
        self.console.print("\n", answer_panel, "\n")

    def show_simulation_step(self, summary: Dict[str, Any]):
        """Show a summary of a simulation step."""
        if summary.get("events"):
            for event in summary["events"]:
                if event.get("type") in ["season_change", "day_change"]:
                    continue  # Skip routine time events
                self.console.print(f"[yellow]⦿[/yellow] {event.get('description', 'An event occurred')}")

        # Show some agent actions (sampling)
        if summary.get("agent_actions"):
            actions = summary["agent_actions"][:3]  # Show first 3
            for action in actions:
                agent = action.get("agent", "Someone")
                act = action.get("action", "did something")
                self.console.print(f"[dim]  • {agent} → {act}[/dim]")

    def show_simulation_summary(self, summaries: List[Dict[str, Any]]):
        """Show summary of multiple simulation steps."""
        total_events = sum(len(s.get("events", [])) for s in summaries)
        total_actions = sum(len(s.get("agent_actions", [])) for s in summaries)

        self.console.print(f"\n[cyan]Simulation advanced {len(summaries)} ticks[/cyan]")
        self.console.print(f"[dim]  Events: {total_events} | Agent actions: {total_actions}[/dim]\n")

    def prompt(self, message: str) -> str:
        """Get input from user."""
        return self.console.input(f"[bold cyan]{message}[/bold cyan] ")

    def print(self, message: str, style: str = "white"):
        """Print a message."""
        self.console.print(message, style=style)

    def clear(self):
        """Clear the console."""
        self.console.clear()
