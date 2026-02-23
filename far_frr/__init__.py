"""FAR / FRR / EER from genuine and impostor similarity scores."""
import math

__all__ = ["rates_at", "evaluate", "threshold_for_far"]


def rates_at(genuine, impostor, threshold):
    far = sum(1 for s in impostor if s >= threshold) / len(impostor)
    frr = sum(1 for s in genuine if s < threshold) / len(genuine)
    return {"threshold": threshold, "far": far, "frr": frr}


def _mean_var(xs):
    m = sum(xs) / len(xs)
    return m, sum((x - m) ** 2 for x in xs) / len(xs)


def evaluate(genuine, impostor):
    if not genuine or not impostor:
        return {"ok": False, "error": "need at least one genuine and one impostor score"}
    best = None
    for t in sorted(set(genuine) | set(impostor)):
        r = rates_at(genuine, impostor, t)
        gap = abs(r["far"] - r["frr"])
        if best is None or gap < best[0]:
            best = (gap, r)
    r = best[1]
    gm, gv = _mean_var(genuine)
    im, iv = _mean_var(impostor)
    denom = math.sqrt((gv + iv) / 2)
    return {"ok": True, "eer": (r["far"] + r["frr"]) / 2, "eer_threshold": r["threshold"], "far_at_eer": r["far"], "frr_at_eer": r["frr"],
            "d_prime": (gm - im) / denom if denom else None, "genuine_mean": gm, "impostor_mean": im,
            "counts": {"genuine": len(genuine), "impostor": len(impostor)}}


def threshold_for_far(genuine, impostor, target_far):
    for t in sorted(set(genuine) | set(impostor)):
        r = rates_at(genuine, impostor, t)
        if r["far"] <= target_far:
            return {"ok": True, **r}
    return {"ok": False, "error": "no threshold reaches that FAR with these scores"}
