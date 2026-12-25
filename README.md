# Five-minute high-protein bowl entry

This repository contains a small Python 3.13 program that writes one plain-text competition entry. It uses only the Python standard library and makes no network requests.

## Run

From the repository root, choose an output directory and run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

When `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` is also accepted:

```sh
OUTPUT_DIR=out python3 main.py
```

If neither variable is set, the destination is `/output`. The program creates the destination directory and any missing parents.

For either command above, expect the result at `out/entry.txt`. The file is UTF-8 encoded and contains exactly the entry bytes, with no trailing newline. The program prints the entry character count to stderr.

## License

MIT; see `LICENSE`.

[![make.fun · u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/AARenor/mf_u_bryanphan_one_bowl_five_minu_3_0433/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/AARenor/mf_u_bryanphan_one_bowl_five_minu_3_0433/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
