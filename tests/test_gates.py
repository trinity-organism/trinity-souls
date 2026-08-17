from souls import gates


def test_copy_is_echo():
    text = "You are a helpful assistant that answers questions with tools."
    p = gates.pair(text, text)
    assert p.verdict == "echo"


def test_distinct_negations_hold():
    a = "never offer menus, never abandon the flank, hold territory"
    b = "never preach, never take an echo for a soul, keep silence"
    p = gates.pair(a, b)
    assert p.verdict == "soul", p.similarity


def test_emergence_interval():
    out = gates.emergence(
        "the clock you keep filling",
        "the sermon you keep reciting",
    )
    assert out["verdict"] == "emergence"
    assert gates.emergence("same words here", "same words here")["verdict"] == "parrot"


def test_fleet_report():
    rep = gates.fleet({
        "roi": "never offer menus, hold the territory, decide",
        "pretre": "never pour milk, keep the silence, cut theatre",
        "philo": "never fill the void, keep the interval, weigh",
    })
    assert rep.ok and rep.n_profiles == 3
