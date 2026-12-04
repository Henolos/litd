"""Parameterized, synthetic COM-BENCH kernel for AFF invariants.

This module is a test harness, not a gameplay implementation. All numeric
arguments are supplied by callers; the module defines no canonical balance
values and is not registered as an enabled scenario.
"""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Effect:
    effect_id: str
    kind: str
    sources: tuple[str, ...]
    causes: tuple[str, ...]
    intensity: int
    expires_at: int
    stacks: int = 1


@dataclass(frozen=True)
class State:
    effects: tuple[Effect, ...] = ()
    injuries: tuple[str, ...] = ()
    derived_states: tuple[str, ...] = ()


def _replace_effect(state: State, updated: Effect) -> State:
    return replace(
        state,
        effects=tuple(updated if e.effect_id == updated.effect_id else e for e in state.effects),
    )


def apply_control(
    state: State,
    *,
    effect_id: str,
    source_id: str,
    cause_id: str,
    now: int,
    duration: int,
    intensity: int,
    stack_cap: int,
) -> State:
    """Apply a synthetic control effect without refreshing an active window.

    The instance-stack mode and its cap are test inputs, not adopted gameplay
    policy. Reapplication during the active window may change the synthetic
    stack count but must preserve the existing expiry.
    """
    if not effect_id or not source_id or not cause_id:
        raise ValueError("effect_id, source_id, and cause_id are required")
    if duration <= 0 or stack_cap <= 0 or intensity < 0:
        raise ValueError("invalid synthetic policy")

    existing = next(
        (e for e in state.effects if e.effect_id == effect_id and e.kind == "control"),
        None,
    )
    if existing is not None and now < existing.expires_at:
        sources = existing.sources
        if source_id not in sources:
            sources = sources + (source_id,)
        causes = existing.causes
        if cause_id not in causes:
            causes = causes + (cause_id,)
        return _replace_effect(
            state,
            replace(
                existing,
                sources=sources,
                causes=causes,
                stacks=min(existing.stacks + 1, stack_cap),
            ),
        )

    new_effect = Effect(
        effect_id=effect_id,
        kind="control",
        sources=(source_id,),
        causes=(cause_id,),
        intensity=intensity,
        expires_at=now + duration,
    )
    if existing is None:
        return replace(state, effects=state.effects + (new_effect,))
    return _replace_effect(state, new_effect)


def resolve_fire_against_gel(
    state: State,
    *,
    gel_effect_id: str,
    fire_sufficient: bool,
    partial_reduction: int = 0,
    burn: Effect | None = None,
) -> State:
    """Apply only the validated sufficient-fire relation to synthetic state.

    Potency thresholds and the sub-threshold reduction amount remain external
    parameters. A supplied burn is a separate event; this function never
    creates one automatically. Injuries and unrelated effects are preserved.
    """
    effects = state.effects
    if fire_sufficient:
        effects = tuple(e for e in effects if e.effect_id != gel_effect_id)
    elif partial_reduction:
        effects = tuple(
            replace(e, intensity=max(0, e.intensity - partial_reduction))
            if e.effect_id == gel_effect_id else e
            for e in effects
        )
    if burn is not None and all(e.effect_id != burn.effect_id for e in effects):
        effects = effects + (burn,)
    return replace(state, effects=effects)


def control_refresh_violations(before: State, after: State, now: int) -> tuple[str, ...]:
    """Return trace violations when reapplication lengthens an active control."""
    after_by_id = {e.effect_id: e for e in after.effects if e.kind == "control"}
    violations = []
    for previous in before.effects:
        if previous.kind != "control" or now >= previous.expires_at:
            continue
        current = after_by_id.get(previous.effect_id)
        if current is not None and current.expires_at > previous.expires_at:
            violations.append("CONTROL_DURATION_REFRESHED")
    return tuple(violations)


def tick(state: State, now: int) -> State:
    """Expire only effects whose caller-supplied absolute time has elapsed."""
    return replace(state, effects=tuple(e for e in state.effects if e.expires_at > now))
