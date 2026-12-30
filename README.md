# Creative Fatigue Alert

A small Python tool that tells you which ads are getting tired, before they waste more budget.

## Why I made this

I run paid media campaigns, and checking every ad by hand takes time. Usually we notice a tired ad too late, after the cost has already gone up. This tool does the first check for me.

## How it works

It compares the last 3 days of each ad with the 7 days before that, and looks for 3 signals:

| Signal | Flag when |
|---|---|
| CTR | drops 20% or more |
| Cost per lead | goes up 25% or more |
| Frequency | is 3 or higher |

Then it gives each ad a status:

- **REFRESH**: 2 or more signals, time for a new creative
- **WATCH**: only 1 signal, could be just noise
- **OK**: stable
- **LOW DATA**: not enough leads to judge
- **TOO NEW**: less than 10 days of data, so it's still learning

The limits are only starting points. You can change them in the CONFIG part at the top of the script.

## Try it

You only need Python 3, nothing else to install.

```
python creative_fatigue_alert.py
```

Result with the sample data:

```
REFRESH   Video - Morning Class    CTR -30%, cost per lead +36%, frequency 3.4
WATCH     Carousel - Teachers      frequency 3.2
OK        Static - Free Trial      stable
OK        Video - Student Story    stable
TOO NEW   Static - New Year Promo  still learning, not enough days
```

To use your own data, export a daily ad report with the same columns as `sample_data.csv`.

## What it can't do

- It doesn't know why an ad drops. It could be fatigue, but also a price change, a holiday, or a new competitor.
- It only reads a CSV. It's not connected to any ad platform.

## Notes

All data here is made up, for an imaginary language school. No client data is used.

I'm a marketer, not a developer. I built this with help from Claude (AI).
