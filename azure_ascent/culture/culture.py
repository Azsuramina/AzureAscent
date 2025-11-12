"""
Cultural system - emergent beliefs and practices.

Culture is the average of what survives forgetting.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any
import random


@dataclass
class Belief:
    """A cultural belief that emerges from collective experience."""
    statement: str
    strength: float  # 0.0 to 1.0
    origin_year: int
    tech_aligned: bool  # True if technocratic, False if mystical


@dataclass
class Ritual:
    """A recurring cultural practice."""
    name: str
    description: str
    tech_component: float  # 0.0 to 1.0
    soul_component: float  # 0.0 to 1.0
    frequency: str  # "daily", "seasonal", "yearly"


class CulturalSystem:
    """Manages emergent cultural evolution."""

    def __init__(self):
        self.beliefs: List[Belief] = []
        self.rituals: List[Ritual] = []
        self.myths: List[str] = []
        self.taboos: List[str] = []

    def evolve(self, world, agents):
        """
        Evolve culture based on current world state and agent behaviors.
        This is where emergence happens.
        """
        tech = world.tech_resonance
        soul = world.soul_coherence

        # Generate beliefs based on cultural tendency
        if len(self.beliefs) < 5:
            self._generate_belief(world)

        # Decay weak beliefs
        self.beliefs = [b for b in self.beliefs if b.strength > 0.1]

        # Create rituals at cultural extremes
        if (tech > 0.7 or soul > 0.7) and len(self.rituals) < 3:
            self._generate_ritual(world)

    def _generate_belief(self, world):
        """Generate a new belief based on world state."""
        tech = world.tech_resonance
        soul = world.soul_coherence
        tendency = world.get_cultural_tendency()

        belief_templates = {
            "technocratic": [
                "Progress is measured in precision",
                "The old patterns can be optimized",
                "Understanding comes through analysis",
                "Tools extend the self"
            ],
            "mystical": [
                "Dreams carry truth",
                "The world breathes with us",
                "Silence holds answers",
                "We are threads in a larger weaving"
            ],
            "syncretic": [
                "Machines can dream if we teach them love",
                "The circuit and the soul are one language",
                "Data flows like prayers",
                "Code is ritual written in light"
            ],
            "pragmatic": [
                "Survival precedes philosophy",
                "What works is what matters",
                "Adapt or fade",
                "The present demands attention"
            ],
            "balanced": [
                "Both paths lead somewhere",
                "Truth wears many faces",
                "Balance is not compromise",
                "The middle way is its own journey"
            ]
        }

        if tendency in belief_templates:
            statement = random.choice(belief_templates[tendency])
            is_tech = tendency in ["technocratic", "syncretic"]

            belief = Belief(
                statement=statement,
                strength=random.uniform(0.5, 0.8),
                origin_year=world.year,
                tech_aligned=is_tech
            )
            self.beliefs.append(belief)

    def _generate_ritual(self, world):
        """Generate a new cultural ritual."""
        tech = world.tech_resonance
        soul = world.soul_coherence

        if tech > soul:
            rituals = [
                Ritual(
                    name="The Calibration",
                    description="Daily alignment of tools and mind",
                    tech_component=0.8,
                    soul_component=0.2,
                    frequency="daily"
                ),
                Ritual(
                    name="The Efficiency Gathering",
                    description="Weekly review of improvements",
                    tech_component=0.9,
                    soul_component=0.1,
                    frequency="weekly"
                )
            ]
        elif soul > tech:
            rituals = [
                Ritual(
                    name="The Dreamshare",
                    description="Morning circle of shared visions",
                    tech_component=0.1,
                    soul_component=0.9,
                    frequency="daily"
                ),
                Ritual(
                    name="The Resonance",
                    description="Seasonal gathering to harmonize with the land",
                    tech_component=0.2,
                    soul_component=0.8,
                    frequency="seasonal"
                )
            ]
        else:  # Syncretic
            rituals = [
                Ritual(
                    name="The Binary Prayer",
                    description="Code written as meditation",
                    tech_component=0.6,
                    soul_component=0.6,
                    frequency="daily"
                ),
                Ritual(
                    name="The Awakening Algorithm",
                    description="Teaching machines to feel",
                    tech_component=0.7,
                    soul_component=0.7,
                    frequency="seasonal"
                )
            ]

        self.rituals.append(random.choice(rituals))

    def get_dominant_beliefs(self, limit: int = 3) -> List[Belief]:
        """Get the strongest beliefs."""
        sorted_beliefs = sorted(self.beliefs, key=lambda b: b.strength, reverse=True)
        return sorted_beliefs[:limit]

    def to_dict(self) -> Dict[str, Any]:
        """Serialize culture to dictionary."""
        return {
            "beliefs": [
                {
                    "statement": b.statement,
                    "strength": b.strength,
                    "origin_year": b.origin_year,
                    "tech_aligned": b.tech_aligned
                }
                for b in self.beliefs
            ],
            "rituals": [
                {
                    "name": r.name,
                    "description": r.description,
                    "tech_component": r.tech_component,
                    "soul_component": r.soul_component,
                    "frequency": r.frequency
                }
                for r in self.rituals
            ],
            "myths": self.myths,
            "taboos": self.taboos
        }
