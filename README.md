# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun rank · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/kunala23/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun reward · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/kunala23/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

An original beginner DIY perfume recipe inspired by the publicly known notes
of Black Opium — black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar — written for a small 30 g batch that can be
weighed on a 0.1 g kitchen scale.

## Run

```bash
python3 -P -s main.py
```

This writes the recipe (at most 1000 characters, with grams per ingredient,
mixing steps, maceration and curing time, and patch-test safety notes) to
`/output/entry.txt`.

## Test

```bash
python3 test_main.py
```

The tests check the 1000-character gate, that every public note is present,
that the ingredient grams sum to the stated 30.0 g batch, and that the
maceration, curing and patch-test safety wording is included.

## Safety

Perfume alcohol is flammable. Follow each material supplier's skin-use/IFRA
limit, patch-test before wearing, and do not use on broken or irritated skin.

## License

MIT — see [LICENSE](LICENSE).
