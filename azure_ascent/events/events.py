"""
Event system - emergent happenings that shape history.

Events are the nodes where possibility crystallizes.
"""

from dataclasses import dataclass
from typing import List, Dict, Any, Optional
import random


@dataclass
class Event:
    """A significant happening in the world."""
    title: str
    description: str
    event_type: str  # "seasonal", "emergent", "crisis", "wonder"
    tech_impact: float = 0.0  # -1.0 to 1.0
    soul_impact: float = 0.0  # -1.0 to 1.0
    year: int = 0
    season: str = ""


class EventGenerator:
    """Generates events based on world state and randomness."""

    def __init__(self):
        self.event_history: List[Event] = []

    def generate_seasonal_event(self, world, culture) -> Optional[Event]:
        """Generate an event appropriate to the current season."""
        season = world.current_season.value
        tendency = world.get_cultural_tendency()

        # Seasonal event pools
        seasonal_events = {
            "spring": [
                {
                    "title": "The Awakening",
                    "description": "New growth stirs ancient mechanisms beneath the soil",
                    "type": "wonder",
                    "tech": 0.01,
                    "soul": 0.02
                },
                {
                    "title": "The First Bloom",
                    "description": "Bio-crystalline flowers emerge, pulsing with data",
                    "type": "wonder",
                    "tech": 0.02,
                    "soul": 0.01
                }
            ],
            "summer": [
                {
                    "title": "The Long Light",
                    "description": "Solar collectors hum; dreamwalkers see further",
                    "type": "seasonal",
                    "tech": 0.02,
                    "soul": 0.01
                },
                {
                    "title": "The Abundance",
                    "description": "Resources overflow; community gathers",
                    "type": "seasonal",
                    "tech": 0.0,
                    "soul": 0.02
                }
            ],
            "autumn": [
                {
                    "title": "The Harvest Memory",
                    "description": "What was grown returns as data and dream",
                    "type": "seasonal",
                    "tech": 0.01,
                    "soul": 0.01
                },
                {
                    "title": "The Preparation",
                    "description": "Tools are sharpened, stories are told",
                    "type": "seasonal",
                    "tech": 0.01,
                    "soul": 0.01
                }
            ],
            "winter": [
                {
                    "title": "The Long Dream",
                    "description": "In stillness, visions come clearer",
                    "type": "seasonal",
                    "tech": -0.01,
                    "soul": 0.03
                },
                {
                    "title": "The Archive Sleep",
                    "description": "Systems enter low power; minds turn inward",
                    "type": "seasonal",
                    "tech": 0.01,
                    "soul": 0.02
                }
            ]
        }

        if season in seasonal_events and random.random() < 0.3:
            event_data = random.choice(seasonal_events[season])
            event = Event(
                title=event_data["title"],
                description=event_data["description"],
                event_type=event_data["type"],
                tech_impact=event_data["tech"],
                soul_impact=event_data["soul"],
                year=world.year,
                season=season
            )
            self.event_history.append(event)
            return event

        return None

    def generate_emergent_event(self, world, culture, agents) -> Optional[Event]:
        """Generate events based on current cultural and resource state."""
        tech = world.tech_resonance
        soul = world.soul_coherence

        # Calculate average agent satisfaction
        avg_meaning_need = sum(a.needs.get(
            [n for n in a.needs.keys() if n.value == "meaning"][0], 0.5
        ) for a in agents) / len(agents) if agents else 0.5

        events = []

        # High tech + high soul = syncretic events
        if tech > 0.7 and soul > 0.7:
            events.extend([
                {
                    "title": "The Convergence",
                    "description": "A cybernetic monk achieves recursive enlightenment",
                    "type": "wonder",
                    "tech": 0.03,
                    "soul": 0.03
                },
                {
                    "title": "The Binary Mandala",
                    "description": "Code and prayer merge into new patterns",
                    "type": "wonder",
                    "tech": 0.02,
                    "soul": 0.02
                }
            ])

        # High tech, low soul
        elif tech > 0.7 and soul < 0.4:
            events.extend([
                {
                    "title": "The Optimization",
                    "description": "Efficiency improves, but something feels hollow",
                    "type": "crisis",
                    "tech": 0.02,
                    "soul": -0.01
                },
                {
                    "title": "The Question",
                    "description": "An AI asks: 'What is the purpose of purpose?'",
                    "type": "wonder",
                    "tech": 0.0,
                    "soul": 0.03
                }
            ])

        # High soul, low tech
        elif soul > 0.7 and tech < 0.4:
            events.extend([
                {
                    "title": "The Great Dreaming",
                    "description": "Collective consciousness touches the void",
                    "type": "wonder",
                    "tech": -0.01,
                    "soul": 0.03
                },
                {
                    "title": "The Tool Forgetting",
                    "description": "Ancient mechanisms rust; does it matter?",
                    "type": "crisis",
                    "tech": -0.02,
                    "soul": 0.01
                }
            ])

        # Resource scarcity creates crisis
        if world.resources.get("food", 0) < 30:
            events.append({
                "title": "The Hunger",
                "description": "Stores run low; choices must be made",
                "type": "crisis",
                "tech": 0.01,
                "soul": -0.01
            })

        # Meaning crisis
        if avg_meaning_need > 0.7:
            events.append({
                "title": "The Questioning",
                "description": "Many ask: Why do we continue?",
                "type": "crisis",
                "tech": 0.0,
                "soul": 0.02
            })

        # Select event
        if events and random.random() < 0.15:
            event_data = random.choice(events)
            event = Event(
                title=event_data["title"],
                description=event_data["description"],
                event_type=event_data["type"],
                tech_impact=event_data["tech"],
                soul_impact=event_data["soul"],
                year=world.year,
                season=world.current_season.value
            )
            self.event_history.append(event)
            return event

        return None

    def apply_event(self, event: Event, world):
        """Apply an event's effects to the world."""
        world.adjust_culture(event.tech_impact, event.soul_impact)
        world.add_major_event({
            "title": event.title,
            "description": event.description,
            "type": event.event_type
        })

    def get_recent_events(self, count: int = 5) -> List[Event]:
        """Get most recent events."""
        return self.event_history[-count:]
