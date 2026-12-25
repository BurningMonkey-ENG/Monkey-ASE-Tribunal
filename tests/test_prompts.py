from tribunal.prompts import load_personas, parse_persona


def test_parse_persona_strips_metadata():
    meta, body = parse_persona("---\nid: x\nrole: judge\n---\n\nYou are X.\n")
    assert meta == {"id": "x", "role": "judge"}
    assert body == "You are X."


def test_parse_persona_without_metadata():
    meta, body = parse_persona("Just a prompt.")
    assert meta == {}
    assert body == "Just a prompt."


def test_all_personas_load():
    advocates = load_personas("advocates")
    judges = load_personas("judges")
    assert {p.id for p in advocates} == {
        "jon_snow", "tyrion_lannister", "daenerys_targaryen", "grey_worm"
    }
    assert len(judges) == 3
    for p in advocates + judges:
        assert not p.body.startswith("---")
