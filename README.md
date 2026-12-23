# EmmasThreads

An open standard for starting a fashion house. It covers textiles and fashion design, production and workspace, so that entrepreneurial designers can bring their own clothing and holiday costumes to market.

You buy the package at your price level through [NOMGR](https://github.com/bcroner/NOMGR). It brings the machines, tools, building plans and patterns for that level, plus monthly running costs of 1/3 of the upfront price. The price levels are the same as [SophiesBakeries](https://github.com/bcroner/SophiesBakeries).

| Upfront | Monthly | What it sets up |
|---|---|---|
| $10.0K | $3,333 | One designer in one room |
| $1.00M | $333,333 | An atelier |
| $100M | $33.3M | Regional factories |
| $10.0B | $3.33B | A global brand house |
| $1.00T | $333B | Fiber, mills, factories, stores and recycling |

## Two brands that show what it can do

| Site | Idea | Folder |
|---|---|---|
| extrazipper.com | Sexy clothing for adults, with extra zippers a date can open | `sites/extrazipper` |
| holidaystoo.com | Dark costumes for every holiday, National Cheeseburger Day included | `sites/holidaystoo` |

Each folder is a complete static site with no server and no build. Both draft a sewing pattern from the visitor's measurements. To publish one, upload its folder to any static host and point the domain there.

## Specification

Version 0.1, draft:

- [docs/SPEC.md](docs/SPEC.md): all five price levels, both brands, and how orders reach NOMGR
- [docs/TIER-10K.md](docs/TIER-10K.md): the $10.0K studio in detail
- [docs/HARDWARE.md](docs/HARDWARE.md): our own open sewing machines, embroidery machines, T-shirt press, robot and buildings

## Check it

`make test` checks the budget, power, NOMGR amounts and pattern geometry (Python 3 and Node, no packages). `make nomgr NOMGR=path/to/NOMGR` runs our orders through NOMGR's own trade check.

## License

GNU Affero GPL, version 3 or later. Machine design files in `hardware/` use CERN-OHL-S-2.0; see [hardware/README.md](hardware/README.md).
