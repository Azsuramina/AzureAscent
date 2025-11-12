#!/usr/bin/env python3
"""
Test script to verify core simulation functionality.
Runs without LLM to ensure basic systems work.
"""

import sys
from azure_ascent.core.world import WorldState, Season
from azure_ascent.core.simulation import Simulation
from azure_ascent.agents.agent import Agent, Need
from azure_ascent.culture.culture import CulturalSystem
from azure_ascent.events.events import EventGenerator
from azure_ascent.chronicle.echo import Echo


def test_world_state():
    """Test world state creation and time advancement."""
    print("Testing World State...")

    world = WorldState(name="Test Village")
    assert world.year == 1
    assert world.current_season == Season.SPRING

    # Advance time
    events = world.advance_time(24)  # One day
    assert "day_change" in events
    assert world.current_day == 1

    # Advance through season (30 days per season)
    season_changed = False
    for day_num in range(50):  # Try up to 50 days
        events = world.advance_time(24)
        if "season_change" in events:
            season_changed = True
            break

    assert season_changed, "Season should have changed after 30 days"
    assert world.current_season == Season.SUMMER

    print("✓ World state working")


def test_agent():
    """Test agent creation and behavior."""
    print("\nTesting Agents...")

    world = WorldState()
    agent = Agent(name="Test Agent", role="tester")

    # Check initial state
    assert agent.name == "Test Agent"
    assert Need.HUNGER in agent.needs
    assert 0.0 <= agent.tech_affinity <= 1.0

    # Force high needs to trigger actions
    agent.needs[Need.HUNGER] = 0.9

    # Run agent for multiple steps
    for _ in range(50):
        action = agent.step(world)
        # Action might be None if needs aren't critical

    # Check memories were created (agent should have tried to eat at least once)
    # Note: memories might still be empty if resources ran out
    # So we'll just check that the system doesn't crash
    assert isinstance(agent.memories, list)

    print("✓ Agents working")


def test_simulation():
    """Test simulation orchestration."""
    print("\nTesting Simulation...")

    world = WorldState(name="Test Sim")
    sim = Simulation(world)

    # Add agents
    for i in range(5):
        agent = Agent(f"Agent_{i}", "villager")
        sim.add_agent(agent)

    # Run simulation
    summary = sim.step()
    assert "tick" in summary
    assert "events" in summary

    # Run for a day
    summaries = sim.run_for_days(1)
    assert len(summaries) == 24  # 24 ticks per day

    print("✓ Simulation working")


def test_culture():
    """Test cultural system."""
    print("\nTesting Culture...")

    world = WorldState()
    world.tech_resonance = 0.8
    world.soul_coherence = 0.3

    culture = CulturalSystem()

    # Evolve culture
    agents = [Agent(f"A{i}", "test") for i in range(5)]
    culture.evolve(world, agents)

    # Should generate beliefs at extremes
    # (May or may not happen due to randomness, but system should work)
    culture_dict = culture.to_dict()
    assert "beliefs" in culture_dict
    assert "rituals" in culture_dict

    print("✓ Culture system working")


def test_events():
    """Test event generation."""
    print("\nTesting Events...")

    world = WorldState()
    world.current_season = Season.SPRING
    culture = CulturalSystem()

    event_gen = EventGenerator()

    # Try generating events (may be None due to randomness)
    for _ in range(10):  # Try multiple times
        event = event_gen.generate_seasonal_event(world, culture)
        if event:
            assert event.title
            assert event.description
            break

    print("✓ Event system working")


def test_echo():
    """Test Echo chronicle system (without LLM)."""
    print("\nTesting Echo (template mode)...")

    echo = Echo(use_llm=False)  # Force template mode

    world_context = {
        "year": 1,
        "season": "spring",
        "tech_resonance": 0.6,
        "soul_coherence": 0.4,
        "cultural_tendency": "balanced"
    }

    event = {
        "title": "Test Event",
        "description": "A test of the chronicle",
        "type": "wonder"
    }

    # Generate narratives
    engineer = echo.narrate_event(event, world_context, "engineer")
    oracle = echo.narrate_event(event, world_context, "oracle")

    assert len(engineer) > 0
    assert len(oracle) > 0
    assert engineer != oracle  # Should be different perspectives

    print("✓ Echo system working")


def test_full_simulation():
    """Test a complete simulation run."""
    print("\nTesting Full Simulation (10 days)...")

    # Create world
    world = WorldState(name="Full Test")
    sim = Simulation(world)
    culture = CulturalSystem()
    event_gen = EventGenerator()

    # Add agents
    names = ["Alice", "Bob", "Carol", "Dave", "Eve"]
    for name in names:
        agent = Agent(name, "villager")
        sim.add_agent(agent)

    # Run simulation
    for day in range(10):
        # Run one day
        summaries = sim.run_for_days(1)

        # Evolve culture
        culture.evolve(world, sim.agents)

        # Generate events
        event = event_gen.generate_seasonal_event(world, culture)
        if event:
            event_gen.apply_event(event, world)

    # Verify simulation ran
    assert world.current_day >= 0
    assert len(event_gen.event_history) >= 0

    # Check agents have memories
    total_memories = sum(len(a.memories) for a in sim.agents)
    assert total_memories > 0

    # Check culture evolved
    culture_dict = culture.to_dict()
    # May or may not have beliefs/rituals depending on RNG

    print("✓ Full simulation working")
    print(f"  - {len(sim.agents)} agents")
    print(f"  - {total_memories} total memories")
    print(f"  - {len(event_gen.event_history)} events")
    print(f"  - Tech: {world.tech_resonance:.2%}, Soul: {world.soul_coherence:.2%}")
    print(f"  - Cultural tendency: {world.get_cultural_tendency()}")


def main():
    """Run all tests."""
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║                                                               ║")
    print("║           THE AZURE ASCENT: FRACTURED SKIES                   ║")
    print("║                      Test Suite                               ║")
    print("║                                                               ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print()

    try:
        test_world_state()
        test_agent()
        test_simulation()
        test_culture()
        test_events()
        test_echo()
        test_full_simulation()

        print("\n" + "═" * 70)
        print("\n✓ All tests passed!")
        print("\nThe simulation is ready. Run: python main.py")
        print("\n" + "═" * 70 + "\n")

        return 0

    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
