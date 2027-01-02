# Member 1 Presentation Speaker Notes

The revised deck uses one chart and its explanation per slide. It contains 15 slides.

## Slide 1: Popularity is concentrated at low scores

**Key statistic** Median 7 | mean 15.358.

Right-skewed. The largest bin, 0.00–4.65, contains 28,102 tracks. The middle half ranges from 0 to 26. Popularity scores are not stream counts.

20 bins. IQR flags 1,115 potential outliers (1.79%), which are not automatically errors.

## Slide 2: Most popularity values sit below the upper tail

**Key statistic** Q1 0 | median 7 | Q3 26.

The box shows the middle half of scores. A longer upper tail and points beyond the whiskers mark unusual values.

The 1.5 × IQR rule flags 1,115 records (1.79%) for review. Flags do not confirm errors.

## Slide 3: Track duration clusters around four minutes

**Key statistic** Median 3.939 min | IQR 3.204–4.772.

The distribution has a long right tail. The 2.26–4.44 minute bin contains 34,364 tracks. The maximum is 76.358 minutes.

The IQR rule flags 2,272 records (3.65%). Durations are shown in minutes while source milliseconds remain unchanged.

## Slide 4: Tempo is centered near 118 BPM

**Key statistic** Median 117.995 BPM | mean 117.991.

Mean and median are nearly identical, consistent with a roughly symmetric distribution by the project’s skewness rule.

The largest bin, 123.41–130.27 BPM, contains 7,813 tracks. The IQR rule flags 377 values (0.61%).

## Slide 5: Acousticness has its largest bin near zero

**Key statistic** Median 0.286 | mean 0.363.

The largest 30-bin interval is 0.00–0.03, with 10,547 tracks. The KDE is a smoothed estimate.

There are 62,204 valid observations. No values fall beyond the 1.5 × IQR fences.

## Slide 6: Loudness clusters between −8 and −6 dB

**Key statistic** Median −7.505 dB | mean −8.945 dB.

The distribution is left-skewed. The largest bin is −7.51 to −5.77 dB and contains 13,279 tracks.

The IQR rule flags 4,021 potential outliers (6.46%) for review. The lower tail reaches −60 dB.

## Slide 7: Energy and danceability peak high; valence spans the range

**Key statistic** Energy modal bin 0.80–0.83 | 3,359 tracks.

This image contains separate panels for energy, danceability and valence. Energy and danceability lean toward higher scores. Valence spans more of its range.

The energy interval is the most populated of 30 equal-width histogram bins. It is an estimated modal interval.

## Slide 8: Speechiness is concentrated near zero

**Key statistic** Median 0.049 | mean 0.088.

The distribution is right-skewed. The largest bin is 0.03–0.06, containing 31,844 tracks.

The IQR rule flags 7,322 values (11.77%). These are statistical flags, not confirmed errors.

## Slide 9: Instrumentalness is heavily concentrated near zero

**Key statistic** Median 0.000025 | Q3 0.0152.

The first histogram bin contains 47,866 tracks. The distribution has a long right tail.

The IQR rule flags 14,172 values (22.78%), the largest flagged count among these features. Tracks remain in the data.

## Slide 10: Most liveness scores are low

**Key statistic** Median 0.125 | mean 0.195.

The distribution is right-skewed. The largest bin is 0.10–0.13, containing 14,877 tracks.

The IQR rule flags 4,184 values (6.73%). The score alone does not establish a track’s recording context.

## Slide 11: Key code 0 is most frequent; code 3 is least frequent

**Key statistic** Code 0: 8,101 (13.02%) | code 3: 1,636 (2.63%).

Bars count track entries for codes 0 through 11 in numerical order. Each code is a category label.

Percentages use 62,204 valid records. There are 35 missing key values, reported separately.

## Slide 12: Major mode appears more often than Minor

**Key statistic** Major 36,511 (58.70%) | Minor 25,693 (41.30%).

Code 1 is Major and code 0 is Minor. The chart describes the mix of track rows.

Percentages use 62,204 valid records. The 35 missing mode values are excluded. This is not listener preference.

## Slide 13: Time-signature code 4 dominates the records

**Key statistic** Code 4: 53,260 (85.62%) | code 0: 23 (0.04%).

Values are treated as categories. No continuous trend is inferred from code numbers.

Percentages use 62,204 valid observations. There are 35 missing values, reported separately.

## Slide 14: English leads; Unknown is a recorded label

**Key statistic** English 23,389 (37.58%) | Unknown 13,005 (20.90%).

Tamil follows Unknown with 12,609 (20.26%). All seven observed labels appear in the chart.

Percentages use 62,239 valid records. Unknown is a recorded category, not a missing value. Language has no missing rows.

## Slide 15: Artist bars count exact labels in the track rows

**Key statistic** Top 10 exact artist_name labels.

Each bar counts rows for one exact artist label. Collaborations can appear together as one label.

Counts describe representation in this file, not streams, listener preference or popularity.
