"""Synthetic unit fixtures; values here are not gameplay balance decisions."""
import unittest

from experimental.com_bench_affliction_model import (
    Effect, State, apply_control, control_refresh_violations,
    resolve_fire_against_gel, tick,
)


class AfflictionKernelTests(unittest.TestCase):
    def test_t01_control_reapplication_does_not_refresh_and_stack_is_capped(self):
        # Synthetic fixture only: expiry, cap, and intensity are not game values.
        state = apply_control(
            State(), effect_id="stun", source_id="attack-a", cause_id="event-a", now=0,
            duration=4, intensity=1, stack_cap=2,
        )
        first = state.effects[0]
        state = apply_control(
            state, effect_id="stun", source_id="attack-b", cause_id="event-b", now=1,
            duration=4, intensity=9, stack_cap=2,
        )
        state = apply_control(
            state, effect_id="stun", source_id="attack-c", cause_id="event-c", now=2,
            duration=4, intensity=9, stack_cap=2,
        )
        effect = state.effects[0]
        self.assertEqual(effect.expires_at, first.expires_at)
        self.assertEqual(effect.stacks, 2)
        self.assertEqual(effect.sources, ("attack-a", "attack-b", "attack-c"))
        self.assertEqual(effect.causes, ("event-a", "event-b", "event-c"))
        self.assertEqual(tick(state, first.expires_at).effects, ())

    def test_t01_negative_fixture_detects_refresh_attempt(self):
        state = State(effects=(
            Effect("stun", "control", ("attack-a",), ("event-a",), 1, 4),
        ))
        refreshed = State(effects=(
            Effect("stun", "control", ("attack-a", "attack-b"),
                   ("event-a", "event-b"), 1, 6, 2),
        ))
        self.assertEqual(
            control_refresh_violations(state, refreshed, 1),
            ("CONTROL_DURATION_REFRESHED",),
        )
        self.assertEqual(control_refresh_violations(state, state, 1), ())

    def test_t02_sufficient_fire_removes_gel_burn_is_separate_and_injury_persists(self):
        gel = Effect("gel-1", "gel", ("cold-source",), ("event-gel",), 3, 5)
        poison = Effect("poison-1", "poison", ("poison-source",), ("event-poison",), 2, 6)
        burn = Effect("burn-1", "burn", ("fire-source",), ("event-fire",), 1, 4)
        state = State(effects=(gel, poison), injuries=("lesion-1",))
        result = resolve_fire_against_gel(
            state, gel_effect_id="gel-1", fire_sufficient=True, burn=burn,
        )
        self.assertEqual({e.effect_id for e in result.effects}, {"poison-1", "burn-1"})
        self.assertEqual(result.injuries, ("lesion-1",))
        self.assertEqual(result.derived_states, ())

    def test_t02_insufficient_fire_applies_only_the_supplied_synthetic_reduction(self):
        gel = Effect("gel-1", "gel", ("cold-source",), ("event-gel",), 3, 5)
        state = State(effects=(gel,), injuries=("lesion-1",))
        result = resolve_fire_against_gel(
            state, gel_effect_id="gel-1", fire_sufficient=False, partial_reduction=1,
        )
        self.assertEqual(result.effects[0].intensity, 2)
        self.assertEqual(result.effects[0].expires_at, gel.expires_at)
        self.assertEqual(result.injuries, state.injuries)

    def test_t03_three_effect_clocks_resolve_independently(self):
        state = State(effects=(
            Effect("gel-1", "gel", ("cold",), ("event-gel",), 2, 5),
            Effect("poison-1", "poison", ("venom",), ("event-poison",), 3, 3),
            Effect("stun-1", "control", ("impact",), ("event-impact",), 1, 2),
        ))
        after = tick(state, 2)
        self.assertEqual({e.effect_id for e in after.effects}, {"gel-1", "poison-1"})
        gel = next(e for e in after.effects if e.effect_id == "gel-1")
        poison = next(e for e in after.effects if e.effect_id == "poison-1")
        self.assertEqual((gel.intensity, gel.expires_at), (2, 5))
        self.assertEqual((poison.intensity, poison.expires_at), (3, 3))


if __name__ == "__main__":
    unittest.main()
