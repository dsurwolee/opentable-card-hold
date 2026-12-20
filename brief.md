# Should we launch the card hold?

## Background

About 1 in 10 reservations on OpenTable never shows up. The restaurant holds the table, turns other guests away, and earns nothing from it. Restaurants have asked us to hold a credit card at booking and charge a fee when nobody arrives.

We tested this in October 2026. Each diner was put in one of two groups at random, the first time they opened a booking page, and stayed in it:

- **Control** booked the way they always had.
- **Card hold** had to enter a card to finish booking.

## The question

No-shows are down in the card hold group, and the product team wants to launch to everyone on Monday. **Should they?** Tell us whether to launch, for whom, and why.

## The data

| File | What's in it |
| --- | --- |
| `diners.csv` | One row per diner in the test, assigned the first time they opened a booking page. |
| `reservations.csv` | One row per reservation those diners made. |
| `reservation_events.csv` | The history of every reservation. One row each time its status changed. |
| `restaurants.csv` | The restaurants that took part. |

## What to hand in

1. **Your notebook**, with the analysis behind your answer. It should run from top to bottom.
2. **A short memo** to the product lead: your decision, the result that convinced you, and one risk to watch after launch.

## What we look for

- You check the data before you trust it.
- You measure what matters to the business, and say how sure you are.
- Your recommendation is clear, and it follows from your numbers.
