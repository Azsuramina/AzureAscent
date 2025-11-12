"""
Agent - autonomous beings with needs, memories, and beliefs.

Each agent is a potential world-shaper.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from enum import Enum
import random
import math


class Need(Enum):
    """Fundamental agent needs."""
    HUNGER = "hunger"  # Physical sustenance
    REST = "rest"  # Sleep and recovery
    CONNECTION = "connection"  # Social bonds
    MEANING = "meaning"  # Purpose and understanding


@dataclass
class Memory:
    """A memory - events agents remember and feel about."""
    description: str
    valence: float  # -1.0 (painful) to 1.0 (joyful)
    intensity: float  # 0.0 to 1.0 (how important)
    tick: int  # When it happened
    tags: List[str] = field(default_factory=list)

    def decay(self, amount: float = 0.01):
        """Memories fade over time."""
        self.intensity = max(0.0, self.intensity - amount)


@dataclass
class Trait:
    """Personality trait that influences behavior."""
    name: str
    value: float  # 0.0 to 1.0


class Agent:
    """An autonomous agent in the simulation."""

    def __init__(self, name: str, role: str = "villager"):
        self.name = name
        self.role = role

        # Needs (0.0 = satisfied, 1.0 = critical)
        self.needs = {
            Need.HUNGER: random.uniform(0.2, 0.5),
            Need.REST: random.uniform(0.2, 0.5),
            Need.CONNECTION: random.uniform(0.2, 0.5),
            Need.MEANING: random.uniform(0.3, 0.6),
        }

        # Personal alignment (independent of world culture)
        self.tech_affinity = random.uniform(0.3, 0.7)
        self.soul_affinity = random.uniform(0.3, 0.7)

        # Personality traits
        self.traits = [
            Trait("curiosity", random.uniform(0.3, 0.9)),
            Trait("sociability", random.uniform(0.2, 0.8)),
            Trait("pragmatism", random.uniform(0.3, 0.8)),
            Trait("mysticism", random.uniform(0.2, 0.8)),
        ]

        # Memory system
        self.memories: List[Memory] = []
        self.max_memories = 50

        # State
        self.current_action: Optional[str] = None
        self.energy = random.uniform(0.6, 1.0)

    def step(self, world) -> Optional[str]:
        """
        Take one step in the simulation.
        Returns action taken, if notable.
        """
        # Decay old memories
        for memory in self.memories:
            memory.decay(0.005)

        # Remove very faded memories
        self.memories = [m for m in self.memories if m.intensity > 0.05]

        # Increase needs over time
        self._update_needs(world)

        # Decide on action based on needs and personality
        action = self._choose_action(world)

        if action:
            self._perform_action(action, world)
            return action

        return None

    def _update_needs(self, world):
        """Update needs based on time and environment."""
        # Base need increases
        self.needs[Need.HUNGER] = min(1.0, self.needs[Need.HUNGER] + 0.02)
        self.needs[Need.REST] = min(1.0, self.needs[Need.REST] + 0.015)
        self.needs[Need.CONNECTION] = min(1.0, self.needs[Need.CONNECTION] + 0.01)
        self.needs[Need.MEANING] = min(1.0, self.needs[Need.MEANING] + 0.005)

        # Seasonal effects
        if world.current_season.value == "winter":
            self.needs[Need.REST] = min(1.0, self.needs[Need.REST] + 0.01)
            self.needs[Need.MEANING] = min(1.0, self.needs[Need.MEANING] + 0.01)

    def _choose_action(self, world) -> Optional[str]:
        """Choose action based on needs and personality."""
        # Find most pressing need
        most_pressing = max(self.needs.items(), key=lambda x: x[1])
        need, urgency = most_pressing

        # Critical needs override everything
        if urgency > 0.8:
            if need == Need.HUNGER:
                return "gather_food"
            elif need == Need.REST:
                return "rest"
            elif need == Need.CONNECTION:
                return "socialize"
            elif need == Need.MEANING:
                # Choose based on affinity
                if self.soul_affinity > self.tech_affinity:
                    return "meditate"
                else:
                    return "tinker"

        # Otherwise, personality-driven actions
        if urgency > 0.5:
            if need == Need.MEANING:
                # Meaning-seeking actions based on alignment
                if self.soul_affinity > 0.6:
                    return random.choice(["meditate", "ritual", "dream"])
                elif self.tech_affinity > 0.6:
                    return random.choice(["tinker", "analyze", "build"])
                else:
                    return "ponder"

            elif need == Need.CONNECTION:
                return random.choice(["socialize", "storytelling"])

        return None

    def _perform_action(self, action: str, world):
        """Execute an action and update state."""
        self.current_action = action

        # Action effects
        if action == "gather_food":
            if world.consume_resource("food", 1.0):
                self.needs[Need.HUNGER] = max(0.0, self.needs[Need.HUNGER] - 0.4)
                self.add_memory(
                    "Ate well",
                    valence=0.3,
                    intensity=0.3,
                    tags=["food", "survival"],
                    world=world
                )
            else:
                self.add_memory(
                    "Could not find food",
                    valence=-0.5,
                    intensity=0.6,
                    tags=["hunger", "scarcity"],
                    world=world
                )

        elif action == "rest":
            self.needs[Need.REST] = max(0.0, self.needs[Need.REST] - 0.5)
            self.energy = min(1.0, self.energy + 0.3)

        elif action == "socialize":
            self.needs[Need.CONNECTION] = max(0.0, self.needs[Need.CONNECTION] - 0.3)
            self.add_memory(
                f"Shared time with others",
                valence=0.4,
                intensity=0.4,
                tags=["connection", "community"],
                world=world
            )

        elif action == "meditate":
            self.needs[Need.MEANING] = max(0.0, self.needs[Need.MEANING] - 0.3)
            world.adjust_culture(tech_delta=-0.001, soul_delta=0.002)
            if world.consume_resource("dreamstuff", 0.5):
                self.add_memory(
                    "Touched something beyond words",
                    valence=0.6,
                    intensity=0.7,
                    tags=["spiritual", "transcendence"],
                    world=world
                )

        elif action == "tinker":
            self.needs[Need.MEANING] = max(0.0, self.needs[Need.MEANING] - 0.3)
            world.adjust_culture(tech_delta=0.002, soul_delta=-0.001)
            if world.consume_resource("materials", 1.0):
                self.add_memory(
                    "Built something new",
                    valence=0.5,
                    intensity=0.6,
                    tags=["creation", "technology"],
                    world=world
                )

        elif action == "ritual":
            self.needs[Need.MEANING] = max(0.0, self.needs[Need.MEANING] - 0.2)
            self.needs[Need.CONNECTION] = max(0.0, self.needs[Need.CONNECTION] - 0.2)
            world.adjust_culture(tech_delta=0.0, soul_delta=0.003)

        elif action == "storytelling":
            self.needs[Need.CONNECTION] = max(0.0, self.needs[Need.CONNECTION] - 0.3)
            self.needs[Need.MEANING] = max(0.0, self.needs[Need.MEANING] - 0.1)

    def add_memory(self, description: str, valence: float, intensity: float,
                   tags: List[str], world):
        """Add a new memory."""
        memory = Memory(
            description=description,
            valence=valence,
            intensity=intensity,
            tick=world.current_tick,
            tags=tags
        )
        self.memories.append(memory)

        # Trim old memories if too many
        if len(self.memories) > self.max_memories:
            # Keep most intense memories
            self.memories.sort(key=lambda m: m.intensity, reverse=True)
            self.memories = self.memories[:self.max_memories]

    def get_alignment_summary(self) -> Dict[str, float]:
        """Return agent's cultural alignment."""
        return {
            "tech_affinity": self.tech_affinity,
            "soul_affinity": self.soul_affinity,
            "dominant": "tech" if self.tech_affinity > self.soul_affinity else "soul"
        }

    def get_emotional_state(self) -> Dict[str, Any]:
        """Analyze recent memories for emotional state."""
        if not self.memories:
            return {"mood": "neutral", "average_valence": 0.0}

        # Weight recent memories more heavily
        recent = self.memories[-10:]
        total_valence = sum(m.valence * m.intensity for m in recent)
        total_intensity = sum(m.intensity for m in recent)

        avg_valence = total_valence / total_intensity if total_intensity > 0 else 0.0

        if avg_valence > 0.3:
            mood = "content"
        elif avg_valence < -0.3:
            mood = "troubled"
        else:
            mood = "neutral"

        return {
            "mood": mood,
            "average_valence": avg_valence,
            "memory_count": len(self.memories)
        }

    def get_most_significant_memory(self) -> Optional[Memory]:
        """Return the most intense memory."""
        if not self.memories:
            return None
        return max(self.memories, key=lambda m: m.intensity)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize agent to dictionary."""
        return {
            "name": self.name,
            "role": self.role,
            "needs": {k.value: v for k, v in self.needs.items()},
            "tech_affinity": self.tech_affinity,
            "soul_affinity": self.soul_affinity,
            "traits": [{"name": t.name, "value": t.value} for t in self.traits],
            "memories": [
                {
                    "description": m.description,
                    "valence": m.valence,
                    "intensity": m.intensity,
                    "tick": m.tick,
                    "tags": m.tags
                }
                for m in self.memories
            ],
            "energy": self.energy
        }
