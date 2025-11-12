# Quick Start Guide

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd AzureAscent

# Install dependencies
pip install -r requirements.txt

# (Optional) Install Ollama for LLM integration
# Visit https://ollama.ai to install Ollama
# Then pull a small model:
ollama pull phi3
# or
ollama pull mistral
```

## Running the Simulation

### Interactive Mode (Recommended)

```bash
python main.py
```

This starts the interactive mode where you can:
- **status** or **s**: View current world state
- **step N**: Advance simulation by N ticks (hours)
- **advance N days**: Fast-forward N days
- **chronicle** or **c**: View recent events with dual-lens narration
- **culture**: See current beliefs and rituals
- **ask [question]**: Ask the Echo about the world
- **quit** or **q**: Exit

### Auto-Run Mode

```bash
# Run simulation for 30 days and display results
python main.py --auto 30
```

### Without LLM

If you don't have Ollama installed:

```bash
python main.py --no-llm
```

The simulation will use template-based narratives instead of AI-generated ones.

## Example Session

```
⦿ status               # See current world state
⦿ advance 7 days       # Let a week pass
⦿ chronicle            # Read what happened (in both Engineer and Oracle voices)
⦿ culture              # See what beliefs emerged
⦿ ask Why are they building?    # Question the Echo
⦿ advance 30 days      # Let a month pass
⦿ status               # See how the culture shifted
```

## Understanding the Output

### Cultural Metrics

- **Tech Resonance** (0-100%): How technologically-focused the culture is
- **Soul Coherence** (0-100%): How spiritually-focused the culture is

These aren't opposing forces! High tech + high soul = syncretic culture (cybernetic monks who believe AI can achieve enlightenment through love).

### Cultural Tendencies

- **Technocratic**: High tech, low soul - optimization-focused
- **Mystical**: High soul, low tech - dream and ritual-focused
- **Syncretic**: High both - machines and spirits as one
- **Pragmatic**: Low both - survival-focused
- **Balanced**: Middle path

### Event Types

- **Wonder**: Something amazing happened
- **Crisis**: Something challenging occurred
- **Seasonal**: Natural cycle events
- **Emergent**: Unpredictable emergence from agent behavior

## The Dual Lenses

Every event is narrated through two perspectives:

**Engineer Lens** (Blue): Technical, analytical, data-driven
*"Pattern detected: population stress levels increasing. Resource allocation suboptimal."*

**Oracle Lens** (Magenta): Mythic, symbolic, meaning-seeking
*"The people hunger not for bread, but for purpose. The old stories no longer feed them."*

Both are true. Both are incomplete.

## Tips for Witnessing

1. **Let time flow**: Many interesting patterns emerge over 50+ days
2. **Watch the metrics**: Sudden shifts in Tech/Soul indicate something significant
3. **Read the beliefs**: Cultural beliefs tell you what the agents experienced
4. **Ask questions**: The Echo can provide insight into patterns you notice
5. **Don't optimize**: This isn't about winning - it's about watching meaning emerge

## Customization

Edit these files to customize your experience:

- `azure_ascent/events/events.py`: Add new event types
- `azure_ascent/culture/culture.py`: Add belief/ritual templates
- `main.py`: Change village size, starting conditions
- `azure_ascent/agents/agent.py`: Modify agent behavior and needs

## Philosophy

Remember: You are not playing this simulation. You are witnessing it.

The agents aren't following your commands - they're pursuing needs, forming beliefs, and creating culture. Your role is to observe, interpret, and perhaps ask questions that help you understand the emergent patterns.

**This is not a game about winning. It is a machine for wonder.**

---

*"In the Azure Ascent, we do not ask what is real. We ask what is remembered, and what it means."*
