# Should OpenTable hold a card for every booking?

A data scientist case study with simulated data, from [DataInterview](https://www.datainterview.com/projects/opentable-card-hold).

Restaurants lose money when a party books and never shows up. In this test, half of the diners had to enter a card to finish booking. No-shows fell, and the question is whether restaurants seated more people.

## Recommendation

**Hold a card for parties of 5 or more.**

Hold a card for parties of 5 or more only. The hold halved no-shows, but fewer people booked, so people seated per diner did not change overall. Large parties seated 16% more people with a hold, and small parties seated 8% fewer. After launch, watch for parties of 5 that book as 4 to avoid the card.

![Change in people seated per diner, with 95% intervals](figures/effect.svg)

## Results

| | Control | Card hold |
| --- | ---: | ---: |
| Diners in the test | 17,911 | 18,089 |
| Reservations that never showed up | 10.2% | 5.0% |
| People seated per diner | 1.901 | 1.896 |

| People seated per diner, card hold minus control | Change | 95% interval |
| --- | ---: | ---: |
| All parties | −0.005 | −0.068 to +0.059 |
| Parties of 1 to 4 | −0.101 | −0.144 to −0.059 |
| Parties of 5 or more | +0.097 | +0.052 to +0.141 |

## Method

1. **Split:** checked that diners were divided evenly between the groups with a chi-square test (p = 0.35).
2. **Outcome:** took the last event of each reservation, because the log has a row for every change.
3. **Metric:** counted people seated for every diner in the test, with 0 for those who never sat down. No-shows alone miss people who gave up at the card form.
4. **Party size:** repeated the comparison for small and large parties, each with a 95% interval.

## Run it

```bash
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

The notebook reads the tables in `data/`. The full case is in [brief.md](brief.md).
