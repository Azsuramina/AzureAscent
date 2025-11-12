"""
World state and simulation core.

The world remembers everything. Time flows in seasons.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from enum import Enum
import random
import json
from pathlib import Path


class Season(Enum):
    """The four seasons that cycle through the world."""
    SPRING = "spring"  # Growth, hope, new beginnings
    SUMMER = "summer"  # Abundance, activity, expansion
    AUTUMN = "autumn"  # Harvest, reflection, preparation
    WINTER = "winter"  # Scarcity, introspection, dreams


@dataclass
class WorldState:
    """The complete state of the simulated world."""

    # Time tracking
    current_tick: int = 0
    current_day: int = 0
    current_season: Season = Season.SPRING
    year: int = 1

    # Cultural metrics (0.0 to 1.0)
    tech_resonance: float = 0.5
    soul_coherence: float = 0.5

    # World memory
    chronicle_entries: List[Dict[str, Any]] = field(default_factory=list)
    major_events: List[Dict[str, Any]] = field(default_factory=list)

    # Environmental state
    resources: Dict[str, float] = field(default_factory=lambda: {
        "food": 100.0,
        "materials": 50.0,
        "artifacts": 0.0,
        "dreamstuff": 10.0  # For spiritual practices
    })

    # Village name
    name: str = "Unnamed Settlement"

    def advance_time(self, ticks: int = 1) -> List[str]:
        """Advance time and return any triggered events."""
        events = []

        self.current_tick += ticks

        # Each day is 24 ticks (hours)
        if self.current_tick >= 24:
            self.current_tick = 0
            self.current_day += 1
            events.append("day_change")

            # Each season is 30 days
            if self.current_day >= 30:
                self.current_day = 0
                self._advance_season()
                events.append("season_change")

        return events

    def _advance_season(self):
        """Cycle to the next season."""
        seasons = list(Season)
        current_idx = seasons.index(self.current_season)
        next_idx = (current_idx + 1) % len(seasons)
        self.current_season = seasons[next_idx]

        # New year begins with spring
        if self.current_season == Season.SPRING:
            self.year += 1

    def adjust_culture(self, tech_delta: float, soul_delta: float):
        """
        Adjust cultural alignment based on agent actions.
        These values drift based on collective behavior.
        """
        self.tech_resonance = max(0.0, min(1.0, self.tech_resonance + tech_delta))
        self.soul_coherence = max(0.0, min(1.0, self.soul_coherence + soul_delta))

    def add_chronicle_entry(self, entry: Dict[str, Any]):
        """Add an entry to the world's memory."""
        entry["timestamp"] = {
            "year": self.year,
            "season": self.current_season.value,
            "day": self.current_day,
            "tick": self.current_tick
        }
        self.chronicle_entries.append(entry)

    def add_major_event(self, event: Dict[str, Any]):
        """Record a major event that shapes civilization."""
        event["timestamp"] = {
            "year": self.year,
            "season": self.current_season.value
        }
        self.major_events.append(event)

    def consume_resource(self, resource: str, amount: float) -> bool:
        """Attempt to consume a resource. Returns success."""
        if resource not in self.resources:
            return False

        if self.resources[resource] >= amount:
            self.resources[resource] -= amount
            return True
        return False

    def add_resource(self, resource: str, amount: float):
        """Add to a resource pool."""
        if resource not in self.resources:
            self.resources[resource] = 0.0
        self.resources[resource] += amount

    def get_cultural_tendency(self) -> str:
        """Return the dominant cultural tendency."""
        tech = self.tech_resonance
        soul = self.soul_coherence

        if tech > 0.7 and soul < 0.3:
            return "technocratic"
        elif soul > 0.7 and tech < 0.3:
            return "mystical"
        elif tech > 0.6 and soul > 0.6:
            return "syncretic"  # The cybernetic monks
        elif tech < 0.4 and soul < 0.4:
            return "pragmatic"  # Survival-focused
        else:
            return "balanced"

    def to_dict(self) -> Dict[str, Any]:
        """Serialize world state to dictionary."""
        return {
            "current_tick": self.current_tick,
            "current_day": self.current_day,
            "current_season": self.current_season.value,
            "year": self.year,
            "tech_resonance": self.tech_resonance,
            "soul_coherence": self.soul_coherence,
            "chronicle_entries": self.chronicle_entries,
            "major_events": self.major_events,
            "resources": self.resources,
            "name": self.name
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'WorldState':
        """Deserialize world state from dictionary."""
        state = cls()
        state.current_tick = data.get("current_tick", 0)
        state.current_day = data.get("current_day", 0)
        state.current_season = Season(data.get("current_season", "spring"))
        state.year = data.get("year", 1)
        state.tech_resonance = data.get("tech_resonance", 0.5)
        state.soul_coherence = data.get("soul_coherence", 0.5)
        state.chronicle_entries = data.get("chronicle_entries", [])
        state.major_events = data.get("major_events", [])
        state.resources = data.get("resources", {})
        state.name = data.get("name", "Unnamed Settlement")
        return state

    def save(self, filepath: Path):
        """Save world state to file."""
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def load(cls, filepath: Path) -> 'WorldState':
        """Load world state from file."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        return cls.from_dict(data)
