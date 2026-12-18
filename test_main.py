"""Checks for the Kitchen Perfumery entry text."""

import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("entry_main", os.path.join(HERE, "main.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TEXT = mod.RECIPE.strip()


def test_length_gate():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)


def test_all_public_notes_present():
    low = TEXT.lower()
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in low, note


def test_grams_sum_to_batch():
    # Parse only the ingredient list, not the "0.1g scale" mention.
    ingredient_list = TEXT.split("):", 1)[1]
    grams = [float(g) for g in re.findall(r"(\d+\.\d+)g", ingredient_list)]
    # Last match is the stated total; the rest must sum to it.
    assert abs(sum(grams[:-1]) - grams[-1]) < 0.05, grams
    assert grams[-1] == 30.0


def test_steps_maceration_and_safety():
    low = TEXT.lower()
    for phrase in ("macerate", "14 days", "cure", "patch-test",
                   "24 hours", "flammable", "alcohol"):
        assert phrase in low, phrase


if __name__ == "__main__":
    test_length_gate()
    test_all_public_notes_present()
    test_grams_sum_to_batch()
    test_steps_maceration_and_safety()
    print(f"all tests passed; entry is {len(TEXT)} chars")
