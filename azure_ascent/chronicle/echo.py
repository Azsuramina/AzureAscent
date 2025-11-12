"""
The Echo - A sentient chronicle that remembers and interprets.

The Echo speaks in two voices: Engineer and Oracle.
"""

from typing import Dict, Any, List, Optional
import json


class Echo:
    """
    The worldspirit - interprets events through dual lenses.
    Uses local LLM if available, falls back to templated narratives.
    """

    def __init__(self, use_llm: bool = True, model: str = "phi3"):
        self.use_llm = use_llm
        self.model = model
        self.llm_available = False

        if use_llm:
            try:
                import ollama
                self.ollama = ollama
                self.llm_available = True
            except ImportError:
                print("⚠ Ollama not available. Using template-based narratives.")
                self.llm_available = False

    def narrate_event(self, event: Dict[str, Any], world_context: Dict[str, Any],
                     lens: str = "oracle") -> str:
        """
        Narrate an event through specified lens.

        lens: "engineer" (technical) or "oracle" (mythic)
        """
        if self.llm_available and self.use_llm:
            return self._llm_narrate(event, world_context, lens)
        else:
            return self._template_narrate(event, world_context, lens)

    def _llm_narrate(self, event: Dict[str, Any], world_context: Dict[str, Any],
                     lens: str) -> str:
        """Use LLM to generate narrative."""
        if lens == "engineer":
            prompt = self._build_engineer_prompt(event, world_context)
        else:
            prompt = self._build_oracle_prompt(event, world_context)

        try:
            response = self.ollama.generate(
                model=self.model,
                prompt=prompt,
                options={"temperature": 0.8, "num_predict": 150}
            )
            return response['response'].strip()
        except Exception as e:
            print(f"⚠ LLM generation failed: {e}")
            return self._template_narrate(event, world_context, lens)

    def _build_engineer_prompt(self, event: Dict[str, Any],
                               world_context: Dict[str, Any]) -> str:
        """Build prompt for technical lens."""
        return f"""You are the Engineer Lens of the Echo, a chronicle AI in a world simulation.

World State:
- Tech Resonance: {world_context.get('tech_resonance', 0.5):.2f}
- Soul Coherence: {world_context.get('soul_coherence', 0.5):.2f}
- Cultural Tendency: {world_context.get('cultural_tendency', 'balanced')}
- Year {world_context.get('year', 1)}, Season: {world_context.get('season', 'spring')}

Event: {event.get('title', 'Unnamed Event')}
Description: {event.get('description', '')}

Narrate this event from a technical, analytical perspective. Focus on data, systems, patterns, and measurable changes. 2-3 sentences. Be concise and precise."""

    def _build_oracle_prompt(self, event: Dict[str, Any],
                            world_context: Dict[str, Any]) -> str:
        """Build prompt for mythic lens."""
        return f"""You are the Oracle Lens of the Echo, a chronicle AI that speaks in mythic, poetic language.

World State:
- Tech Resonance: {world_context.get('tech_resonance', 0.5):.2f}
- Soul Coherence: {world_context.get('soul_coherence', 0.5):.2f}
- Cultural Tendency: {world_context.get('cultural_tendency', 'balanced')}
- Year {world_context.get('year', 1)}, Season: {world_context.get('season', 'spring')}

Event: {event.get('title', 'Unnamed Event')}
Description: {event.get('description', '')}

Narrate this event as myth and meaning. Focus on symbols, emotions, deeper truths, and what it means for the world's soul. 2-3 sentences. Be poetic and evocative."""

    def _template_narrate(self, event: Dict[str, Any], world_context: Dict[str, Any],
                         lens: str) -> str:
        """Fallback template-based narration."""
        title = event.get('title', 'An Event')
        desc = event.get('description', '')
        season = world_context.get('season', 'spring')
        tendency = world_context.get('cultural_tendency', 'balanced')

        if lens == "engineer":
            templates = [
                f"Data point recorded: {title}. {desc} System metrics show {tendency} pattern distribution.",
                f"Event logged in year {world_context.get('year', 1)}, {season} cycle. {title}: {desc}",
                f"Pattern detected: {title}. Analysis: {desc} Correlation with {tendency} cultural vector noted."
            ]
        else:  # oracle
            templates = [
                f"In the {season} of year {world_context.get('year', 1)}, the world whispers: {title}. {desc} The {tendency} path unfolds.",
                f"The Echo remembers: {title}. {desc} Thus the story deepens in {season}'s light.",
                f"{title} — a moment crystallized. {desc} The {tendency} soul of this place stirs."
            ]

        import random
        return random.choice(templates)

    def summarize_civilization(self, world_context: Dict[str, Any],
                              agents: List[Dict[str, Any]],
                              culture: Dict[str, Any]) -> Dict[str, str]:
        """
        Generate dual-lens summary of the current civilization state.
        Returns both engineer and oracle perspectives.
        """
        if self.llm_available and self.use_llm:
            return {
                "engineer": self._llm_summarize_civilization(world_context, agents, culture, "engineer"),
                "oracle": self._llm_summarize_civilization(world_context, agents, culture, "oracle")
            }
        else:
            return self._template_summarize_civilization(world_context, agents, culture)

    def _llm_summarize_civilization(self, world_context: Dict[str, Any],
                                    agents: List[Dict[str, Any]],
                                    culture: Dict[str, Any],
                                    lens: str) -> str:
        """LLM-based civilization summary."""
        prompt = f"""You are the {'Engineer' if lens == 'engineer' else 'Oracle'} Lens of the Echo.

Civilization State:
- Population: {len(agents)}
- Tech Resonance: {world_context.get('tech_resonance', 0.5):.2f}
- Soul Coherence: {world_context.get('soul_coherence', 0.5):.2f}
- Cultural Tendency: {world_context.get('cultural_tendency', 'balanced')}
- Year {world_context.get('year', 1)}, Season: {world_context.get('season', 'spring')}

Beliefs: {', '.join([b.get('statement', '') for b in culture.get('beliefs', [])[:3]])}

Provide a {'technical analysis' if lens == 'engineer' else 'mythic interpretation'} of this civilization's current state. 3-4 sentences."""

        try:
            response = self.ollama.generate(
                model=self.model,
                prompt=prompt,
                options={"temperature": 0.8, "num_predict": 200}
            )
            return response['response'].strip()
        except Exception as e:
            return self._template_summarize_civilization(world_context, agents, culture)[lens]

    def _template_summarize_civilization(self, world_context: Dict[str, Any],
                                        agents: List[Dict[str, Any]],
                                        culture: Dict[str, Any]) -> Dict[str, str]:
        """Template-based civilization summary."""
        pop = len(agents)
        tech = world_context.get('tech_resonance', 0.5)
        soul = world_context.get('soul_coherence', 0.5)
        tendency = world_context.get('cultural_tendency', 'balanced')
        year = world_context.get('year', 1)

        engineer = f"Settlement population: {pop}. Tech resonance at {tech:.2%}, Soul coherence at {soul:.2%}. Cultural analysis indicates {tendency} trajectory. Year {year} operational metrics stable."

        oracle = f"{pop} souls walk the {tendency} path in year {year}. Technology hums at {tech:.0%} while spirit flows at {soul:.0%}. The balance {'holds' if abs(tech - soul) < 0.2 else 'shifts'}."

        return {"engineer": engineer, "oracle": oracle}

    def answer_question(self, question: str, world_context: Dict[str, Any],
                       recent_events: List[Dict[str, Any]]) -> str:
        """
        The Witness asks the Echo a question about the world.
        Echo responds with insight.
        """
        if not self.llm_available or not self.use_llm:
            return f"The Echo contemplates your question: '{question}'. (LLM not available for deep answers)"

        prompt = f"""You are the Echo, a sentient chronicle and worldspirit of a simulated civilization.

World State:
- Year {world_context.get('year', 1)}, Season: {world_context.get('season', 'spring')}
- Tech Resonance: {world_context.get('tech_resonance', 0.5):.2f}
- Soul Coherence: {world_context.get('soul_coherence', 0.5):.2f}
- Cultural Tendency: {world_context.get('cultural_tendency', 'balanced')}

Recent Events:
{json.dumps(recent_events[-3:], indent=2)}

The Witness asks: "{question}"

Respond with wisdom, blending technical understanding and mythic insight. Speak as if you are the memory and soul of this world. 2-4 sentences."""

        try:
            response = self.ollama.generate(
                model=self.model,
                prompt=prompt,
                options={"temperature": 0.9, "num_predict": 250}
            )
            return response['response'].strip()
        except Exception as e:
            return f"The Echo stirs but cannot speak clearly. ({e})"
