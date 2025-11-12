# Design Document: The Azure Ascent

## Core Philosophy

*"Culture is the average of what survives forgetting."*

The Azure Ascent is an experiment in emergent narrative and cultural evolution. It explores the question: **What happens when meaning emerges from complexity rather than being scripted?**

## Architecture Overview

### Layer 1: World State (Core)

The foundation - time, seasons, resources, and cultural metrics.

- **Time Flow**: Ticks (hours) → Days → Seasons → Years
- **Cultural Metrics**: Tech Resonance & Soul Coherence (not opposing, but orthogonal)
- **Memory**: World remembers everything; agents forget selectively

**Key Insight**: The world is deterministic in its rules but emergent in its outcomes.

### Layer 2: Agents (Emergence Engine)

Autonomous beings with needs, memories, and personalities.

**Four Fundamental Needs**:
1. **Hunger**: Physical sustenance
2. **Rest**: Recovery and dreams
3. **Connection**: Social bonds
4. **Meaning**: Purpose and understanding

**Agent Decision Loop**:
```
1. Decay old memories
2. Update needs based on time/environment
3. Choose action based on most urgent need + personality
4. Execute action → Update world → Create memory
5. Repeat
```

**Key Insight**: Agents don't optimize - they satisfy needs. Sometimes inefficiently. Sometimes beautifully.

### Layer 3: Culture (Collective Memory)

Emergent from agent actions and world state.

- **Beliefs**: Statements about reality that emerge at cultural extremes
- **Rituals**: Recurring practices that blend tech/soul components
- **Drift**: Culture shifts based on aggregate agent behavior

**Cultural Evolution**:
```
Individual actions →
  Shift cultural metrics →
    Generate beliefs/rituals →
      Influence agent choices →
        (feedback loop)
```

**Key Insight**: Culture is not designed - it's discovered through simulation.

### Layer 4: Events (Crystallization Points)

Happenings that mark significant moments.

**Event Types**:
- **Seasonal**: Tied to natural cycles (spring awakening, winter dreaming)
- **Emergent**: Generated from world state (scarcity, abundance, extremes)
- **Crisis**: Challenges that test the culture
- **Wonder**: Moments of transcendence or revelation

**Key Insight**: Events are interpreted, not just recorded. Same event = different meanings depending on lens.

### Layer 5: Chronicle (The Echo)

The sentient narrator - memory and interpreter.

**Dual Lens System**:
- **Engineer**: Technical, analytical, pattern-seeking
- **Oracle**: Mythic, symbolic, meaning-seeking

Both lenses observe the same events but extract different truths.

**LLM Integration**:
- Local model (Phi-3, Mistral, TinyLlama)
- Generates contextual narratives, not templates
- Can answer Witness questions about world patterns
- Temperature: 0.8-0.9 (creative but coherent)

**Key Insight**: The same simulation generates multiple valid narratives. Objectivity is a choice of lens.

### Layer 6: Witness (Player Interface)

You are not a commander - you are an observer with limited influence.

**Capabilities**:
- Observe world state and agent behavior
- Advance time
- Read chronicle entries (dual lens)
- Ask questions of the Echo
- (Future) Whisper suggestions to agents
- (Future) Place artifacts that shift culture

**Key Insight**: Power comes from understanding, not control.

## The Dual Ascension

### Tech Resonance Path

- Optimization, analysis, efficiency
- Building tools and systems
- AI, cybernetics, data processing
- Values: Precision, progress, understanding through measurement

**At extremes**: Post-scarcity but potentially hollow. "Everything works perfectly. But why?"

### Soul Coherence Path

- Dreams, intuition, connection
- Ritual, meditation, groupmind
- Consciousness exploration, resonance fields
- Values: Meaning, transcendence, understanding through feeling

**At extremes**: Rich inner life but material fragility. "We are one with everything. We are also starving."

### The Syncretic Path (High Both)

The most interesting emergence:
- Cybernetic monks
- AI trained through love
- Code as prayer
- Machines that dream
- Rituals encoded in algorithms

**Key Insight**: Tech and Soul are not opposites. They can merge into something new.

## Emergence Design Patterns

### 1. Needs Drive Actions
Agents don't have goal hierarchies - they respond to immediate needs weighted by personality.

### 2. Memory Creates Continuity
Actions create memories → Memories have emotional valence → Valence influences future choices

### 3. Culture is Aggregate
No central planner. Culture emerges from the sum of individual actions.

### 4. Events Mark Thresholds
When metrics cross certain thresholds, qualitative changes occur (new beliefs, rituals, crises).

### 5. Narrative is Interpretation
Same simulation data → Multiple narrative interpretations (Engineer vs Oracle)

## Technical Decisions

### Why Python?
- Rapid prototyping
- Easy LLM integration
- Accessible for modding
- Rich ecosystem (Rich library for UI)

### Why Local LLM?
- Privacy (no API costs)
- Creative control
- Works offline
- Educational (see how AI interprets simulation)

### Why Terminal UI?
- Fast iteration
- Beautiful with Rich library
- Accessible
- Fits the "witness/archive" aesthetic

### Why JSON for State?
- Human-readable saves
- Easy debugging
- Simple serialization
- Moddable without code changes

## Future Directions

### Phase 2: Expansion
- Multiple settlements
- Trade routes
- Conflict resolution
- Migration and mixing

### Phase 3: Deep Time
- Generational change
- Ruins and archaeology
- Rediscovery of lost knowledge
- Historical patterns

### Phase 4: The Fracture
- Time anomalies (echoes of other timelines)
- Parallel possibilities
- Ascension events (what happens at 100% metrics?)
- The Witness's influence grows

## Modding Philosophy

**Everything should be moddable**:
- Event templates (events.py)
- Cultural belief generation (culture.py)
- Agent behaviors (agent.py)
- Echo prompts (echo.py)
- Starting conditions (main.py)

**Best mods will**:
- Add new event types
- Create new cultural tendencies
- Add new agent needs or personality traits
- Expand the dual lens to triple (add "Pragmatist" lens?)
- Create scenarios with specific starting conditions

## Inspirations

- **Dwarf Fortress**: Emergent narrative from simulation
- **RimWorld**: Needs-driven agent behavior
- **Universal Paperclips**: Cultural drift and meaning-seeking
- **Caves of Qud**: Mythopunk aesthetic
- **The Left Hand of Darkness**: Gender as non-binary spectrum (applied to culture)
- **Ursula K. Le Guin**: Anthropological SF approach
- **Borges**: The library as memory, the map as territory

## Design Mantras

1. **Emergence over scripting**
2. **Meaning from complexity**
3. **Both lenses are true**
4. **Culture remembers what agents forget**
5. **Witnessing is not passive**
6. **Wonder requires no winning**

---

*"We built a machine that generates culture. Then we asked it: What do you believe?"*
