# Phase 3 results

Run once on 2027-01-01 with the rules in [METHODOLOGY.md](METHODOLOGY.md), fixed before the run.
Events before the holdout (2024-12-31) only. No holdout return was read.

## Verdicts: large companies, big surprises

| Window | Verdict | Events | Average vs ITA | 95% interval | p | p, Holm | Average vs SPY | 95% interval (SPY) |
|---|---|---|---|---|---|---|---|---|
| before | **no** | 150 | +0.32% | -0.02% to +0.69% | 0.130 | 0.390 | +0.45% | +0.01% to +0.90% |
| reaction | **no** | 173 | +0.03% | -0.12% to +0.20% | 0.708 | 1.000 | +0.04% | -0.16% to +0.24% |
| after | **no** | 111 | +0.08% | -0.63% to +0.80% | 0.945 | 1.000 | -0.26% | -1.24% to +0.75% |

"No" means not detected, not proven absent. The intervals show what could still be hidden.

## Secondary checks

None of these can change a verdict. Their p-values are not corrected for the number of checks.
With ITA, 4 of 46 are below 0.05; about 2 would be expected by chance if the checks were independent, which they are not.
"Random" is the average for random dates.

### Before

| Set | Benchmark | Events | Average | Median | 95% interval | Random | p |
|---|---|---|---|---|---|---|---|
| main | ITA | 150 | +0.32% | +0.24% | -0.02% to +0.69% | +0.03% | 0.130 |
| main | SPY | 150 | +0.45% | +0.46% | +0.01% to +0.90% | +0.03% | 0.058 |
| all big events, overlapping too | ITA | 173 | +0.45% | +0.34% | +0.08% to +0.84% | +0.03% | 0.020 |
| all big events, overlapping too | SPY | 173 | +0.45% | +0.45% | +0.02% to +0.89% | +0.02% | 0.045 |
| without large excluded awards | ITA | 105 | +0.41% | +0.38% | +0.01% to +0.83% | +0.05% | 0.121 |
| without large excluded awards | SPY | 105 | +0.63% | +0.59% | +0.10% to +1.18% | +0.04% | 0.027 |
| without merger periods | ITA | 148 | +0.34% | +0.24% | -0.02% to +0.72% | +0.03% | 0.106 |
| without merger periods | SPY | 148 | +0.49% | +0.46% | +0.06% to +0.94% | +0.03% | 0.038 |
| with D contracts | ITA | 260 | +0.18% | +0.08% | -0.09% to +0.45% | +0.04% | 0.320 |
| with D contracts | SPY | 260 | +0.29% | +0.15% | -0.05% to +0.64% | +0.02% | 0.108 |
| with later announcements | ITA | 156 | +0.30% | +0.24% | -0.05% to +0.65% | +0.03% | 0.150 |
| with later announcements | SPY | 156 | +0.38% | +0.41% | -0.06% to +0.82% | +0.02% | 0.096 |
| KTOS and AVAV | ITA | 30 | +1.40% | +1.38% | -0.33% to +3.08% | +0.47% | 0.383 |
| KTOS and AVAV | SPY | 30 | +1.27% | +1.29% | -0.61% to +3.13% | +0.41% | 0.433 |
| no earlier award date in the text | ITA | 140 | +0.39% | +0.31% | +0.02% to +0.77% | +0.05% | 0.086 |
| no earlier award date in the text | SPY | 140 | +0.54% | +0.59% | +0.07% to +1.01% | +0.05% | 0.031 |
| LMT | ITA | 59 | +0.07% | -0.13% | -0.45% to +0.66% | +0.04% | 0.925 |
| LMT | SPY | 59 | -0.08% | -0.11% | -0.69% to +0.51% | +0.01% | 0.772 |
| RTX | ITA | 23 | +0.47% | +0.56% | -0.21% to +1.21% | +0.12% | 0.380 |
| RTX | SPY | 23 | +0.69% | +0.83% | -0.58% to +2.16% | +0.16% | 0.398 |
| NOC | ITA | 25 | +1.23% | +0.69% | +0.32% to +2.26% | +0.03% | 0.034 |
| NOC | SPY | 25 | +1.72% | +1.43% | +0.74% to +2.76% | +0.02% | 0.003 |
| GD | ITA | 18 | -0.38% | -0.76% | -1.32% to +0.69% | -0.09% | 0.468 |
| GD | SPY | 18 | +0.19% | -0.22% | -1.13% to +1.75% | -0.01% | 0.697 |
| HII | ITA | 25 | +0.38% | +0.45% | -0.55% to +1.31% | +0.01% | 0.503 |
| HII | SPY | 25 | +0.39% | +0.25% | -0.60% to +1.44% | -0.00% | 0.538 |
| KTOS | ITA | 15 | +1.24% | +1.36% | -1.14% to +3.49% | +0.56% | 0.622 |
| KTOS | SPY | 15 | +1.04% | +1.49% | -1.75% to +3.63% | +0.44% | 0.684 |
| AVAV | ITA | 15 | +1.56% | +1.40% | -0.83% to +4.03% | +0.37% | 0.455 |
| AVAV | SPY | 15 | +1.51% | +0.21% | -0.94% to +4.14% | +0.37% | 0.477 |
| small surprises | ITA | 650 | -0.16% | -0.10% | -0.34% to +0.03% | +0.03% | 0.032 |
| small surprises | SPY | 650 | -0.17% | -0.12% | -0.39% to +0.05% | -0.02% | 0.162 |
| big minus small | ITA | 800 | +0.48% | +0.34% | +0.08% to +0.89% | -0.00% | 0.023 |
| big minus small | SPY | 800 | +0.62% | +0.58% | +0.13% to +1.12% | +0.05% | 0.021 |

### Reaction

| Set | Benchmark | Events | Average | Median | 95% interval | Random | p |
|---|---|---|---|---|---|---|---|
| main | ITA | 173 | +0.03% | -0.01% | -0.12% to +0.20% | +0.00% | 0.708 |
| main | SPY | 173 | +0.04% | -0.00% | -0.16% to +0.24% | +0.00% | 0.715 |
| all big events, overlapping too | ITA | 173 | +0.03% | -0.01% | -0.12% to +0.20% | +0.01% | 0.728 |
| all big events, overlapping too | SPY | 173 | +0.04% | -0.00% | -0.16% to +0.24% | +0.00% | 0.729 |
| without large excluded awards | ITA | 151 | +0.01% | -0.02% | -0.16% to +0.20% | +0.01% | 0.961 |
| without large excluded awards | SPY | 151 | +0.03% | +0.03% | -0.18% to +0.25% | +0.01% | 0.818 |
| without merger periods | ITA | 171 | +0.05% | -0.01% | -0.11% to +0.22% | +0.01% | 0.585 |
| without merger periods | SPY | 171 | +0.03% | -0.00% | -0.17% to +0.23% | +0.01% | 0.797 |
| with D contracts | ITA | 310 | +0.03% | -0.01% | -0.08% to +0.15% | +0.01% | 0.698 |
| with D contracts | SPY | 310 | +0.02% | +0.00% | -0.12% to +0.16% | +0.00% | 0.806 |
| with later announcements | ITA | 181 | +0.04% | -0.01% | -0.12% to +0.20% | +0.00% | 0.684 |
| with later announcements | SPY | 181 | +0.03% | -0.02% | -0.16% to +0.23% | +0.00% | 0.782 |
| KTOS and AVAV | ITA | 32 | +0.27% | -0.06% | -0.86% to +1.50% | +0.09% | 0.685 |
| KTOS and AVAV | SPY | 32 | -0.17% | -0.37% | -1.35% to +1.05% | +0.08% | 0.586 |
| LMT | ITA | 76 | +0.16% | +0.09% | -0.09% to +0.43% | +0.01% | 0.192 |
| LMT | SPY | 76 | +0.16% | +0.09% | -0.16% to +0.49% | -0.00% | 0.248 |
| RTX | ITA | 27 | -0.06% | -0.04% | -0.33% to +0.20% | +0.03% | 0.601 |
| RTX | SPY | 27 | +0.14% | +0.04% | -0.31% to +0.63% | +0.03% | 0.679 |
| NOC | ITA | 27 | -0.19% | -0.15% | -0.57% to +0.17% | +0.01% | 0.341 |
| NOC | SPY | 27 | -0.23% | -0.08% | -0.68% to +0.19% | +0.01% | 0.343 |
| GD | ITA | 18 | -0.10% | -0.18% | -0.32% to +0.13% | -0.02% | 0.671 |
| GD | SPY | 18 | -0.12% | -0.15% | -0.35% to +0.14% | -0.01% | 0.633 |
| HII | ITA | 25 | +0.09% | -0.03% | -0.41% to +0.72% | -0.00% | 0.698 |
| HII | SPY | 25 | -0.04% | +0.02% | -0.66% to +0.64% | -0.01% | 0.897 |
| KTOS | ITA | 16 | +0.59% | +0.37% | -1.05% to +2.41% | +0.12% | 0.439 |
| KTOS | SPY | 16 | -0.13% | +0.27% | -1.97% to +1.85% | +0.09% | 0.727 |
| AVAV | ITA | 16 | -0.05% | -0.35% | -1.60% to +1.74% | +0.09% | 0.821 |
| AVAV | SPY | 16 | -0.20% | -0.62% | -1.69% to +1.41% | +0.09% | 0.642 |
| small surprises | ITA | 710 | +0.08% | +0.02% | +0.01% to +0.15% | +0.01% | 0.059 |
| small surprises | SPY | 710 | +0.07% | +0.04% | -0.03% to +0.16% | -0.00% | 0.131 |
| big minus small | ITA | 883 | -0.05% | -0.03% | -0.22% to +0.13% | -0.00% | 0.629 |
| big minus small | SPY | 883 | -0.03% | -0.04% | -0.25% to +0.20% | +0.01% | 0.757 |

### After

| Set | Benchmark | Events | Average | Median | 95% interval | Random | p |
|---|---|---|---|---|---|---|---|
| main | ITA | 111 | +0.08% | +0.26% | -0.63% to +0.80% | +0.10% | 0.945 |
| main | SPY | 111 | -0.26% | +0.10% | -1.24% to +0.75% | +0.02% | 0.577 |
| all big events, overlapping too | ITA | 171 | -0.03% | +0.17% | -0.57% to +0.53% | +0.10% | 0.735 |
| all big events, overlapping too | SPY | 171 | -0.41% | +0.10% | -1.18% to +0.39% | +0.07% | 0.259 |
| without large excluded awards | ITA | 27 | +0.61% | -0.14% | -1.02% to +2.29% | +0.25% | 0.698 |
| without large excluded awards | SPY | 27 | +1.08% | +0.71% | -1.19% to +3.38% | +0.49% | 0.577 |
| without merger periods | ITA | 109 | +0.07% | +0.26% | -0.67% to +0.79% | +0.10% | 0.956 |
| without merger periods | SPY | 109 | -0.19% | +0.16% | -1.21% to +0.83% | +0.05% | 0.630 |
| with D contracts | ITA | 167 | +0.22% | +0.27% | -0.42% to +0.87% | +0.15% | 0.820 |
| with D contracts | SPY | 167 | +0.18% | +0.34% | -0.73% to +1.08% | +0.03% | 0.700 |
| with later announcements | ITA | 114 | +0.22% | +0.30% | -0.51% to +0.97% | +0.09% | 0.750 |
| with later announcements | SPY | 114 | -0.10% | +0.13% | -1.10% to +0.91% | -0.02% | 0.861 |
| KTOS and AVAV | ITA | 29 | +1.63% | +0.84% | -1.98% to +5.28% | +1.77% | 0.948 |
| KTOS and AVAV | SPY | 29 | +1.35% | +1.86% | -2.59% to +5.24% | +1.52% | 0.929 |
| LMT | ITA | 41 | -0.69% | -0.07% | -1.90% to +0.50% | +0.14% | 0.184 |
| LMT | SPY | 41 | -0.78% | -0.17% | -2.57% to +1.03% | -0.02% | 0.296 |
| RTX | ITA | 17 | +1.23% | +1.44% | -0.24% to +2.69% | +0.34% | 0.319 |
| RTX | SPY | 17 | +0.05% | -0.35% | -2.30% to +2.69% | +0.22% | 0.901 |
| NOC | ITA | 19 | -0.58% | -0.50% | -2.26% to +1.03% | +0.17% | 0.523 |
| NOC | SPY | 19 | -1.07% | -0.53% | -3.47% to +1.30% | +0.11% | 0.339 |
| GD | ITA | 15 | +0.91% | +1.67% | -0.74% to +2.44% | -0.22% | 0.211 |
| GD | SPY | 15 | +0.90% | +0.83% | -1.03% to +2.60% | -0.02% | 0.427 |
| HII | ITA | 19 | +0.71% | -1.26% | -1.31% to +2.85% | +0.03% | 0.577 |
| HII | SPY | 19 | +0.49% | -0.68% | -2.00% to +2.94% | -0.08% | 0.681 |
| KTOS | ITA | 14 | +3.29% | +3.16% | -0.68% to +7.29% | +1.77% | 0.600 |
| KTOS | SPY | 14 | +2.92% | +3.04% | -1.62% to +7.53% | +1.32% | 0.587 |
| AVAV | ITA | 15 | +0.07% | -1.85% | -5.49% to +5.93% | +1.74% | 0.580 |
| AVAV | SPY | 15 | -0.12% | -0.61% | -6.01% to +5.97% | +1.65% | 0.552 |
| small surprises | ITA | 508 | +0.40% | +0.29% | -0.04% to +0.84% | +0.13% | 0.185 |
| small surprises | SPY | 508 | +0.27% | +0.02% | -0.21% to +0.77% | -0.07% | 0.142 |
| big minus small | ITA | 619 | -0.32% | -0.03% | -1.15% to +0.52% | -0.03% | 0.525 |
| big minus small | SPY | 619 | -0.53% | +0.08% | -1.64% to +0.60% | +0.09% | 0.254 |

No event was dropped for a missing price.

# Phase 5 results: backtest before the holdout

Run on 2027-01-01 with the rules in [METHODOLOGY.md](METHODOLOGY.md): buy at the day 0 open after each big surprise, sell at
the close of day +20, with costs. **No edge over ITA:** the 95% interval of the net difference includes zero.
Of 205 big events, 149 were traded. The others came while the stock was already held, or would have ended in the holdout.
The holdout has not been read.

| Set | Trades | Return before costs | Net return | ITA, same days | Net minus ITA | 95% interval | Median | Trades that beat ITA |
|---|---|---|---|---|---|---|---|---|
| all | 149 | +1.90% | +1.62% | +1.12% | +0.50% | -0.42% to +1.42% | +0.31% | 56% |
| large companies | 120 | +1.64% | +1.44% | +1.16% | +0.28% | -0.37% to +0.94% | +0.30% | 56% |
| KTOS and AVAV | 29 | +2.98% | +2.37% | +0.99% | +1.38% | -2.58% to +5.22% | +1.41% | 55% |
| LMT | 46 | +0.85% | +0.65% | +0.71% | -0.06% | -1.04% to +0.92% | +0.07% | 52% |
| RTX | 19 | +2.32% | +2.12% | +0.98% | +1.14% | -0.10% to +2.40% | +1.52% | 74% |
| NOC | 19 | +1.28% | +1.07% | +1.75% | -0.68% | -2.60% to +1.29% | -0.37% | 47% |
| GD | 16 | +3.58% | +3.37% | +2.19% | +1.18% | -0.15% to +2.49% | +1.72% | 69% |
| HII | 20 | +1.63% | +1.43% | +0.97% | +0.46% | -1.55% to +2.60% | -0.50% | 45% |
| KTOS | 14 | +4.96% | +4.33% | +1.01% | +3.32% | -1.86% to +8.47% | +1.96% | 64% |
| AVAV | 15 | +1.14% | +0.54% | +0.97% | -0.44% | -6.00% to +5.26% | -1.80% | 47% |

Returns are averages per trade. ITA is counted without costs.

# Final run on the holdout (2024-12-31 to 2026-12-30)

Run once on 2027-01-01 with the rules in [METHODOLOGY.md](METHODOLOGY.md), fixed before any holdout return was read.
**No effect was detected in any window, and the backtest shows no edge over ITA.**

## Verdicts: large companies, big surprises

| Window | Verdict | Events | Average vs ITA | 95% interval | Random dates | p | p, Holm | Average vs SPY | 95% interval (SPY) |
|---|---|---|---|---|---|---|---|---|---|
| before | **no** | 21 | +0.03% | -0.75% to +0.87% | +0.16% | 0.854 | 0.854 | -0.27% | -1.51% to +0.98% |
| reaction | **no** | 21 | -0.29% | -0.76% to +0.19% | +0.03% | 0.308 | 0.615 | -0.25% | -0.85% to +0.33% |
| after | **no** | 18 | -2.12% | -5.94% to +1.09% | +0.52% | 0.078 | 0.233 | -1.75% | -7.11% to +2.98% |

With so few events, only a large effect could be detected. "No" here says little about small effects.

## Backtest

| Set | Trades | Return before costs | Net return | ITA, same days | Net minus ITA | 95% interval | Median | Trades that beat ITA |
|---|---|---|---|---|---|---|---|---|
| all | 20 | +3.72% | +3.48% | +3.09% | +0.39% | -4.73% to +7.48% | -0.65% | 40% |
| large companies | 19 | +0.67% | +0.47% | +2.81% | -2.34% | -5.71% to +0.70% | -0.79% | 37% |
| LMT | 3 | +0.69% | +0.49% | +2.68% | -2.19% | -14.77% to +9.49% | -1.28% | 33% |
| RTX | 7 | +1.82% | +1.62% | +1.78% | -0.16% | -3.64% to +2.76% | -0.30% | 43% |
| NOC | 4 | +1.21% | +1.01% | +5.62% | -4.62% | -8.30% to +0.11% | -5.84% | 25% |
| GD | 2 | +1.52% | +1.32% | +1.17% | +0.15% | -1.85% to +2.15% | +0.15% | 50% |
| HII | 3 | -3.34% | -3.53% | +2.69% | -6.22% | -21.19% to +3.32% | -0.79% | 33% |

KTOS had one trade and AVAV none. That single KTOS trade beat ITA by about 52 points and is the only reason the overall
average is above zero. The 19 large-company trades did 2.34% worse than ITA on average, which is also not a clear difference.

## Secondary checks

With ITA, 0 of 37 are below 0.05 before any correction. Sets with fewer than two events are left out.
Intervals and p-values from two to four events mean very little.

### Before

| Set | Benchmark | Events | Average | Median | 95% interval | Random | p |
|---|---|---|---|---|---|---|---|
| main | ITA | 21 | +0.03% | +0.28% | -0.75% to +0.87% | +0.16% | 0.854 |
| main | SPY | 21 | -0.27% | +0.52% | -1.51% to +0.98% | +0.34% | 0.487 |
| all big events, overlapping too | ITA | 21 | +0.03% | +0.28% | -0.74% to +0.84% | +0.15% | 0.872 |
| all big events, overlapping too | SPY | 21 | -0.27% | +0.52% | -1.51% to +0.99% | +0.33% | 0.503 |
| without large excluded awards | ITA | 14 | +0.18% | +0.01% | -0.79% to +1.31% | +0.08% | 0.905 |
| without large excluded awards | SPY | 14 | -0.37% | -0.64% | -2.05% to +1.40% | +0.22% | 0.596 |
| without merger periods | ITA | 21 | +0.03% | +0.28% | -0.72% to +0.87% | +0.15% | 0.861 |
| without merger periods | SPY | 21 | -0.27% | +0.52% | -1.50% to +0.98% | +0.34% | 0.496 |
| with D contracts | ITA | 48 | -0.06% | +0.30% | -0.96% to +0.78% | +0.05% | 0.804 |
| with D contracts | SPY | 48 | -0.59% | -0.55% | -1.62% to +0.40% | +0.25% | 0.149 |
| with later announcements | ITA | 22 | +0.06% | +0.29% | -0.69% to +0.87% | +0.17% | 0.877 |
| with later announcements | SPY | 22 | -0.19% | +0.59% | -1.38% to +1.02% | +0.34% | 0.552 |
| no earlier award date in the text | ITA | 18 | +0.28% | +0.32% | -0.55% to +1.19% | +0.13% | 0.856 |
| no earlier award date in the text | SPY | 18 | -0.08% | +0.59% | -1.45% to +1.33% | +0.30% | 0.708 |
| LMT | ITA | 3 | -1.17% | -1.23% | -2.61% to +0.34% | +0.45% | 0.448 |
| LMT | SPY | 3 | -1.65% | -2.68% | -3.82% to +1.57% | +0.40% | 0.467 |
| RTX | ITA | 9 | -0.42% | -0.25% | -1.41% to +0.54% | +0.20% | 0.410 |
| RTX | SPY | 9 | +0.14% | +0.66% | -1.02% to +1.05% | +0.52% | 0.723 |
| NOC | ITA | 4 | +2.53% | +1.85% | +1.28% to +4.28% | -0.20% | 0.130 |
| NOC | SPY | 4 | +1.79% | +1.60% | -0.82% to +4.59% | +0.04% | 0.413 |
| GD | ITA | 2 | -0.71% | -0.71% | -2.23% to +0.81% | +0.16% | 0.665 |
| GD | SPY | 2 | +0.84% | +0.84% | -3.75% to +5.44% | +0.11% | 0.786 |
| HII | ITA | 3 | -0.25% | +0.28% | -1.34% to +0.30% | +0.10% | 0.867 |
| HII | SPY | 3 | -3.60% | -2.94% | -5.53% to -2.33% | +0.22% | 0.185 |
| small surprises | ITA | 96 | -0.13% | -0.06% | -0.94% to +0.66% | +0.01% | 0.674 |
| small surprises | SPY | 96 | -0.18% | +0.38% | -1.15% to +0.80% | +0.21% | 0.348 |
| big minus small | ITA | 117 | +0.17% | +0.34% | -0.95% to +1.34% | +0.15% | 0.990 |
| big minus small | SPY | 117 | -0.09% | +0.13% | -1.65% to +1.54% | +0.13% | 0.825 |

### Reaction

| Set | Benchmark | Events | Average | Median | 95% interval | Random | p |
|---|---|---|---|---|---|---|---|
| main | ITA | 21 | -0.29% | -0.40% | -0.76% to +0.19% | +0.03% | 0.308 |
| main | SPY | 21 | -0.25% | -0.20% | -0.85% to +0.33% | +0.07% | 0.438 |
| all big events, overlapping too | ITA | 21 | -0.29% | -0.40% | -0.76% to +0.18% | +0.03% | 0.305 |
| all big events, overlapping too | SPY | 21 | -0.25% | -0.20% | -0.86% to +0.34% | +0.07% | 0.428 |
| without large excluded awards | ITA | 19 | -0.46% | -0.71% | -0.89% to +0.00% | +0.03% | 0.155 |
| without large excluded awards | SPY | 19 | -0.39% | -0.29% | -1.01% to +0.21% | +0.07% | 0.276 |
| without merger periods | ITA | 21 | -0.29% | -0.40% | -0.76% to +0.20% | +0.03% | 0.305 |
| without merger periods | SPY | 21 | -0.25% | -0.20% | -0.85% to +0.34% | +0.07% | 0.424 |
| with D contracts | ITA | 55 | -0.07% | +0.10% | -0.58% to +0.34% | +0.02% | 0.657 |
| with D contracts | SPY | 55 | +0.02% | +0.15% | -0.58% to +0.55% | +0.06% | 0.882 |
| with later announcements | ITA | 22 | -0.33% | -0.56% | -0.79% to +0.14% | +0.03% | 0.232 |
| with later announcements | SPY | 22 | -0.26% | -0.25% | -0.83% to +0.29% | +0.07% | 0.400 |
| LMT | ITA | 3 | -0.38% | -0.71% | -2.60% to +2.16% | +0.12% | 0.593 |
| LMT | SPY | 3 | -1.11% | -1.56% | -2.11% to +0.36% | +0.11% | 0.292 |
| RTX | ITA | 9 | -0.38% | -0.11% | -0.85% to +0.04% | +0.04% | 0.217 |
| RTX | SPY | 9 | -0.53% | -0.29% | -1.40% to +0.19% | +0.10% | 0.239 |
| NOC | ITA | 4 | -0.52% | -0.46% | -1.24% to +0.20% | -0.01% | 0.530 |
| NOC | SPY | 4 | +0.65% | +0.54% | -1.00% to +2.29% | +0.03% | 0.522 |
| GD | ITA | 2 | -0.89% | -0.89% | -0.95% to -0.82% | +0.05% | 0.295 |
| GD | SPY | 2 | -0.62% | -0.62% | -1.84% to +0.60% | +0.04% | 0.542 |
| HII | ITA | 3 | +0.77% | +1.53% | -0.86% to +1.63% | +0.02% | 0.413 |
| HII | SPY | 3 | +0.46% | +0.23% | -0.01% to +1.16% | +0.04% | 0.716 |
| small surprises | ITA | 103 | +0.20% | +0.15% | -0.05% to +0.45% | +0.01% | 0.199 |
| small surprises | SPY | 103 | +0.31% | +0.18% | -0.00% to +0.61% | +0.05% | 0.155 |
| big minus small | ITA | 124 | -0.49% | -0.55% | -1.02% to +0.07% | +0.03% | 0.146 |
| big minus small | SPY | 124 | -0.56% | -0.38% | -1.23% to +0.10% | +0.02% | 0.202 |

### After

| Set | Benchmark | Events | Average | Median | 95% interval | Random | p |
|---|---|---|---|---|---|---|---|
| main | ITA | 18 | -2.12% | -0.17% | -5.94% to +1.09% | +0.52% | 0.078 |
| main | SPY | 18 | -1.75% | +1.10% | -7.11% to +2.98% | +0.78% | 0.214 |
| all big events, overlapping too | ITA | 21 | -1.54% | +0.83% | -4.79% to +1.33% | +0.51% | 0.152 |
| all big events, overlapping too | SPY | 21 | -0.78% | +1.66% | -5.42% to +3.31% | +1.02% | 0.362 |
| without large excluded awards | ITA | 2 | -1.86% | -1.86% | -3.14% to -0.58% | +0.03% | 0.681 |
| without large excluded awards | SPY | 2 | +4.62% | +4.62% | +1.66% to +7.58% | +0.80% | 0.512 |
| without merger periods | ITA | 18 | -2.12% | -0.17% | -5.89% to +1.17% | +0.49% | 0.081 |
| without merger periods | SPY | 18 | -1.75% | +1.10% | -6.97% to +2.94% | +0.74% | 0.219 |
| with D contracts | ITA | 33 | -1.32% | +0.55% | -3.83% to +0.96% | -0.12% | 0.246 |
| with D contracts | SPY | 33 | -1.32% | +1.66% | -5.01% to +2.13% | +0.63% | 0.141 |
| with later announcements | ITA | 19 | -2.09% | -0.58% | -5.55% to +1.05% | +0.56% | 0.071 |
| with later announcements | SPY | 19 | -1.45% | +1.66% | -6.58% to +2.96% | +0.75% | 0.264 |
| LMT | ITA | 3 | -2.21% | +1.89% | -16.42% to +7.90% | +1.63% | 0.402 |
| LMT | SPY | 3 | -2.71% | +6.71% | -27.14% to +12.29% | +0.89% | 0.560 |
| RTX | ITA | 6 | -0.30% | +0.65% | -4.57% to +3.06% | +0.78% | 0.503 |
| RTX | SPY | 6 | -1.27% | +2.03% | -10.28% to +5.03% | +1.54% | 0.290 |
| NOC | ITA | 4 | -3.26% | -5.48% | -7.86% to +2.42% | -0.71% | 0.491 |
| NOC | SPY | 4 | -0.36% | +0.46% | -3.22% to +2.08% | +0.08% | 0.926 |
| GD | ITA | 2 | +1.15% | +1.15% | -0.58% to +2.87% | +0.93% | 0.951 |
| GD | SPY | 2 | +1.49% | +1.49% | -4.59% to +7.58% | +0.09% | 0.784 |
| HII | ITA | 3 | -6.36% | -1.57% | -21.53% to +4.03% | +0.14% | 0.174 |
| HII | SPY | 3 | -5.79% | -10.44% | -17.19% to +10.24% | +0.40% | 0.314 |
| small surprises | ITA | 85 | +0.63% | +1.08% | -0.91% to +2.16% | +0.02% | 0.407 |
| small surprises | SPY | 85 | +1.44% | +1.42% | -0.62% to +3.50% | +0.79% | 0.494 |
| big minus small | ITA | 103 | -2.76% | -1.25% | -6.83% to +0.91% | +0.49% | 0.052 |
| big minus small | SPY | 103 | -3.20% | -0.33% | -8.80% to +2.05% | -0.01% | 0.153 |

No event was dropped for a missing price.
