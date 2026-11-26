# Funniest Sign on a Haunted Server Room Door

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/layerport/haunted-sign-01/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/layerport/haunted-sign-01/reward.svg)](https://make.fun)

Entry for the [Funniest Sign on a Haunted Server Room Door](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a) bounty on [make.fun](https://make.fun).

## The entry

> DO NOT REBOOT THE GHOST. He is the only one who remembers the root password.

The room's ghost isn't a problem to exorcise — he's the only one left
who still knows the root password. Rebooting him would be an outage,
and nobody wants to be the sysadmin who filed that incident report

## How it works

`main.py` (Python 3.13, stdlib only, no network) deterministically writes
the line above to `/output/entry.txt`, then self-checks the gate:
UTF-8 text, 1 to 120 characters, a single non-blank line.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
