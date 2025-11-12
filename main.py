#!/usr/bin/env python3
"""
The Azure Ascent: Fractured Skies

Main entry point for the simulation.
"""

import argparse
import random
from pathlib import Path

from azure_ascent.core.world import WorldState, Season
from azure_ascent.core.simulation import Simulation
from azure_ascent.agents.agent import Agent
from azure_ascent.culture.culture import CulturalSystem
from azure_ascent.events.events import EventGenerator
from azure_ascent.chronicle.echo import Echo
from azure_ascent.ui.display import ChronicleDisplay


class AzureAscent:
    """Main game orchestrator."""

    def __init__(self, use_llm: bool = True):
        # Initialize systems
        self.world = WorldState(name="Echohaven")
        self.simulation = Simulation(self.world)
        self.culture = CulturalSystem()
        self.event_generator = EventGenerator()
        self.echo = Echo(use_llm=use_llm)
        self.display = ChronicleDisplay()

        # Generate initial village
        self._generate_village()

    def _generate_village(self):
        """Generate initial village with 5-10 agents."""
        names = [
            "Kael", "Lyra", "Theron", "Nyx", "Orin",
            "Mira", "Zephyr", "Vesper", "Cyrus", "Aria"
        ]

        roles = [
            "tinkerer", "dreamwalker", "gatherer", "builder",
            "storyteller", "seeker", "gardener", "watcher"
        ]

        num_agents = random.randint(5, 10)

        for i in range(num_agents):
            name = random.choice(names)
            names.remove(name)

            agent = Agent(
                name=name,
                role=random.choice(roles)
            )
            self.simulation.add_agent(agent)

    def run_interactive(self):
        """Run the simulation in interactive mode."""
        self.display.show_banner()

        # Show initial state
        self._show_status()

        running = True

        while running:
            self.display.print("\n" + "═" * 70, style="dim")
            self.display.print("\nCommands: [step N] [advance N days] [status] [chronicle] [culture] [ask] [quit]", style="dim cyan")

            command = self.display.prompt("\n⦿").lower().strip()

            if command == "quit" or command == "q":
                running = False
                self.display.print("\n[dim]The Witness closes their eyes. The world continues without observation.[/dim]\n")

            elif command == "status" or command == "s":
                self._show_status()

            elif command.startswith("step"):
                # Step N ticks
                parts = command.split()
                ticks = int(parts[1]) if len(parts) > 1 else 1
                self._run_simulation(ticks)

            elif command.startswith("advance"):
                # Advance N days
                parts = command.split()
                days = int(parts[1]) if len(parts) > 1 else 1
                self._run_simulation(days * 24)

            elif command == "chronicle" or command == "c":
                self._show_chronicle()

            elif command == "culture":
                self._show_culture()

            elif command.startswith("ask"):
                # Ask the Echo a question
                question = command[3:].strip()
                if not question:
                    question = self.display.prompt("Ask the Echo: ")
                self._ask_echo(question)

            else:
                self.display.print("[yellow]Unknown command. Try: status, step, advance, chronicle, culture, ask, quit[/yellow]")

    def _show_status(self):
        """Display current world status."""
        status = self.simulation.get_status()
        self.display.show_world_status(status)
        self.display.show_agents(status["agents"])

    def _show_chronicle(self):
        """Display recent chronicle entries."""
        recent_events = self.event_generator.get_recent_events(5)

        if not recent_events:
            self.display.print("\n[dim]The chronicle is still young. No major events yet.[/dim]")
            return

        self.display.print("\n[bold cyan]═══ Recent Chronicle Entries ═══[/bold cyan]\n")

        world_context = self._get_world_context()

        for event in recent_events:
            event_dict = {
                "title": event.title,
                "description": event.description,
                "event_type": event.event_type
            }

            engineer_narration = self.echo.narrate_event(event_dict, world_context, "engineer")
            oracle_narration = self.echo.narrate_event(event_dict, world_context, "oracle")

            self.display.show_chronicle_entry(event_dict, engineer_narration, oracle_narration)

    def _show_culture(self):
        """Display current cultural state."""
        self.display.show_culture(self.culture.to_dict())

    def _ask_echo(self, question: str):
        """Ask the Echo a question."""
        world_context = self._get_world_context()
        recent_events = [
            {
                "title": e.title,
                "description": e.description,
                "type": e.event_type
            }
            for e in self.event_generator.get_recent_events(5)
        ]

        answer = self.echo.answer_question(question, world_context, recent_events)
        self.display.show_question_answer(question, answer)

    def _run_simulation(self, ticks: int):
        """Run simulation for N ticks."""
        self.display.print(f"\n[cyan]⦿ Time flows... ({ticks} ticks)[/cyan]\n")

        summaries = []

        for i in range(ticks):
            # Run simulation step
            summary = self.simulation.step()
            summaries.append(summary)

            # Evolve culture periodically
            if i % 24 == 0:  # Once per day
                self.culture.evolve(self.world, self.simulation.agents)

            # Generate events
            if i % 24 == 0 and random.random() < 0.3:  # Seasonal events
                event = self.event_generator.generate_seasonal_event(
                    self.world, self.culture
                )
                if event:
                    self.event_generator.apply_event(event, self.world)
                    self._display_event(event)

            if i % 12 == 0 and random.random() < 0.2:  # Emergent events
                event = self.event_generator.generate_emergent_event(
                    self.world, self.culture, self.simulation.agents
                )
                if event:
                    self.event_generator.apply_event(event, self.world)
                    self._display_event(event)

        self.display.show_simulation_summary(summaries)

    def _display_event(self, event):
        """Display an event as it happens."""
        world_context = self._get_world_context()

        event_dict = {
            "title": event.title,
            "description": event.description,
            "event_type": event.event_type
        }

        engineer_narration = self.echo.narrate_event(event_dict, world_context, "engineer")
        oracle_narration = self.echo.narrate_event(event_dict, world_context, "oracle")

        self.display.show_chronicle_entry(event_dict, engineer_narration, oracle_narration)

    def _get_world_context(self) -> dict:
        """Get current world context for Echo."""
        return {
            "year": self.world.year,
            "season": self.world.current_season.value,
            "day": self.world.current_day,
            "tech_resonance": self.world.tech_resonance,
            "soul_coherence": self.world.soul_coherence,
            "cultural_tendency": self.world.get_cultural_tendency()
        }

    def run_auto(self, days: int = 30):
        """Run simulation automatically for N days."""
        self.display.show_banner()
        self.display.print(f"[cyan]Running simulation for {days} days...[/cyan]\n")

        self._show_status()

        for day in range(days):
            self.display.print(f"\n[bold]═══ Day {day + 1} ═══[/bold]")

            # Run one day
            summaries = self.simulation.run_for_days(1)

            # Evolve culture
            self.culture.evolve(self.world, self.simulation.agents)

            # Generate events
            if random.random() < 0.3:
                event = self.event_generator.generate_seasonal_event(
                    self.world, self.culture
                )
                if event:
                    self.event_generator.apply_event(event, self.world)
                    self._display_event(event)

            if random.random() < 0.2:
                event = self.event_generator.generate_emergent_event(
                    self.world, self.culture, self.simulation.agents
                )
                if event:
                    self.event_generator.apply_event(event, self.world)
                    self._display_event(event)

        self.display.print("\n[bold cyan]═══ Final State ═══[/bold cyan]")
        self._show_status()
        self._show_culture()


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="The Azure Ascent: Fractured Skies - A world simulation"
    )
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="Disable LLM integration (use templates only)"
    )
    parser.add_argument(
        "--auto",
        type=int,
        metavar="DAYS",
        help="Run automatically for N days"
    )

    args = parser.parse_args()

    game = AzureAscent(use_llm=not args.no_llm)

    if args.auto:
        game.run_auto(days=args.auto)
    else:
        game.run_interactive()


if __name__ == "__main__":
    main()
