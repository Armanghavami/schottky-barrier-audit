import json, pathlib, math
import sbdiag
EX = pathlib.Path(__file__).resolve().parents[1] / "examples"
def test_thick_spike_limit():
    # thick spike (small Theta): the reading approaches the barrier (g -> 0) and the deficit grows with Theta
    D = 40.0
    vals = [sbdiag.g(th, D) for th in (0.01, 0.1, 0.3, 1.0, 3.0)]
    assert vals[0] < 0.1 and all(b > a for a, b in zip(vals, vals[1:]))
def test_thin_spike_limit():
    # very thin spike: the reading follows the channel band, g -> D
    D = 10.0
    assert abs(sbdiag.g(50.0, D) - D) < 0.5
def test_eq8_worked_case():
    assert abs(sbdiag.lam_gaa(35, 13.5, 16, 9) - 15.2) < 0.1
def test_examples_verdicts():
    alge = sbdiag.run(json.load(open(EX / "al_ge_device3.json")))
    assert "INCONSISTENT" in alge.splitlines()[1]
    snse2 = sbdiag.run(json.load(open(EX / "snse2_mos2.json")))
    assert "-> consistent" in snse2.splitlines()[1]
