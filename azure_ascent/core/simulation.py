"""
Core simulation orchestrator.

The engine that makes the world breathe.
"""

from typing import List, Optional, Callable
from .world import WorldState, Season
import random


class Simulation:
    """The main simulation engine."""

    def __init__(self, world: WorldState):
        self.world = world
        self.agents: List = []  # Will hold Agent instances
        self.event_handlers: List[Callable] = []
        self.running = False

    def register_event_handler(self, handler: Callable):
        """Register a callback for simulation events."""
        self.event_handlers.append(handler)

    def emit_event(self, event_type: str, data: dict):
        """Emit an event to all registered handlers."""
        for handler in self.event_handlers:
            handler(event_type, data)

    def add_agent(self, agent):
        """Add an agent to the simulation."""
        self.agents.append(agent)

    def step(self) -> dict:
        """
        Perform one simulation step (1 tick/hour).
        Returns a summary of what occurred.
        """
        summary = {
            "tick": self.world.current_tick,
            "day": self.world.current_day,
            "season": self.world.current_season.value,
            "year": self.world.year,
            "events": [],
            "agent_actions": []
        }

        # Update all agents
        for agent in self.agents:
            action = agent.step(self.world)
            if action:
                summary["agent_actions"].append({
                    "agent": agent.name,
                    "action": action
                })

        # Advance world time
        time_events = self.world.advance_time(1)

        for event in time_events:
            if event == "season_change":
                self._handle_season_change()
                summary["events"].append({
                    "type": "season_change",
                    "season": self.world.current_season.value
                })
            elif event == "day_change":
                summary["events"].append({
                    "type": "day_change",
                    "day": self.world.current_day
                })

        # Check for emergent events based on world state
        emergent = self._check_emergent_events()
        if emergent:
            summary["events"].extend(emergent)

        return summary

    def _handle_season_change(self):
        """Handle season transitions."""
        season = self.world.current_season

        # Seasonal resource changes
        if season == Season.SPRING:
            self.world.add_resource("food", 20)
            self.world.add_resource("dreamstuff", 15)
        elif season == Season.SUMMER:
            self.world.add_resource("food", 30)
        elif season == Season.AUTUMN:
            self.world.add_resource("food", 25)
            self.world.add_resource("materials", 10)
        elif season == Season.WINTER:
            self.world.add_resource("dreamstuff", 20)

        # Emit season change event
        self.emit_event("season_change", {
            "season": season.value,
            "year": self.world.year
        })

    def _check_emergent_events(self) -> List[dict]:
        """Check if world conditions trigger emergent events."""
        events = []

        # High tech + high soul = syncretic revelation
        if (self.world.tech_resonance > 0.7 and
            self.world.soul_coherence > 0.7 and
            random.random() < 0.05):
            events.append({
                "type": "revelation",
                "description": "The boundary between machine and spirit grows thin"
            })

        # Resource scarcity
        if self.world.resources.get("food", 0) < 20:
            events.append({
                "type": "scarcity",
                "resource": "food",
                "description": "Food stores run low"
            })

        # Cultural extremes
        tendency = self.world.get_cultural_tendency()
        if tendency in ["technocratic", "mystical"] and random.random() < 0.03:
            events.append({
                "type": "cultural_crisis",
                "tendency": tendency,
                "description": f"The {tendency} path faces internal tensions"
            })

        return events

    def get_status(self) -> dict:
        """Get current simulation status."""
        return {
            "world": {
                "name": self.world.name,
                "year": self.world.year,
                "season": self.world.current_season.value,
                "day": self.world.current_day,
                "tech_resonance": self.world.tech_resonance,
                "soul_coherence": self.world.soul_coherence,
                "cultural_tendency": self.world.get_cultural_tendency(),
                "resources": self.world.resources
            },
            "agents": [
                {
                    "name": agent.name,
                    "role": agent.role,
                    "alignment": agent.get_alignment_summary()
                }
                for agent in self.agents
            ],
            "population": len(self.agents)
        }

    def run_for_ticks(self, ticks: int) -> List[dict]:
        """Run simulation for a number of ticks, return summaries."""
        summaries = []
        for _ in range(ticks):
            summary = self.step()
            summaries.append(summary)
        return summaries

    def run_for_days(self, days: int) -> List[dict]:
        """Run simulation for a number of days."""
        return self.run_for_ticks(days * 24)
