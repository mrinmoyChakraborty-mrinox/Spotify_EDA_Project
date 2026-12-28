# Member 1: Spotify Univariate Analysis Summary

## 1. Introduction

This report describes the Spotify track records supplied for the project. Its purpose is to summarize the distribution of track popularity, duration, audio features, and selected categorical metadata so readers can understand what is represented in this dataset.

Member 1's contribution covers data-quality verification and the documented cleaning, followed by numerical and categorical univariate analysis. The report uses the cleaned `df` from Stage 2 and the outputs saved by the existing working notebook. It describes one variable at a time; it does not test relationships between variables.

## 2. Dataset Overview

The original CSV contained **62,317 rows and 22 columns**. The analysis-relevant numerical variables are popularity, duration, tempo, acousticness, loudness, energy, danceability, valence, speechiness, instrumentalness, and liveness. The categorical variables analyzed are key, mode, time signature, and language.

After the documented cleaning, the working DataFrame contained **62,239 rows and 22 columns**. Numerical counts are 62,239 for popularity and duration, and 62,204 for each of the other nine numerical variables. Categorical counts are 62,204 for key, mode, and time signature, and 62,239 for language.

## 3. Data Quality and Cleaning

The raw-data checks identified **78 exact duplicate rows**, which were removed from a separate working copy. The project-documented sentinel values were replaced only in their documented columns: `-1` in eleven measurement/code columns and `-100000` in loudness. This changed **420 invalid sentinel cells** to missing values across **35 affected records**.

All 35 affected records were retained. Missing values were not imputed because the project instructions supplied no justified replacement values; leaving them missing avoids adding unsupported measurements. Analyses use each variable's available observations, so its count can be lower when a documented sentinel became missing. The original CSV was preserved without modification.

| Cleaning checkpoint | Rows | Columns | Missing cells | Duplicate rows |
|---|---:|---:|---:|---:|
| Original data | 62,317 | 22 | 0 | 78 |
| After exact duplicate removal | 62,239 | 22 | 0 | 0 |
| Final working DataFrame | 62,239 | 22 | 420 | 0 |

## 4. Numerical Univariate Analysis

The analysis covered 11 numerical variables. Duration was converted from milliseconds to a presentation-only `duration_minutes` variable by dividing `duration_ms` by 60,000. The source `duration_ms` values in `df` were preserved.

The table reports count, mean, median, sample standard deviation, minimum, first quartile (Q1), third quartile (Q3), interquartile range (IQR), and maximum. Values are rounded to three decimal places for readability; duration is in minutes, tempo in beats per minute, loudness in decibels, and the other variables are feature scores. The exact unrounded values remain in `outputs/tables/numerical_summary_statistics.csv`.

| Variable | Count | Mean | Median | Std. dev. | Min | Q1 | Q3 | IQR | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Popularity | 62,239 | 15.358 | 7.000 | 18.630 | 0.000 | 0.000 | 26.000 | 26.000 | 93.000 |
| Duration (minutes) | 62,239 | 4.043 | 3.939 | 1.884 | 0.083 | 3.204 | 4.772 | 1.568 | 76.358 |
| Tempo (BPM) | 62,204 | 117.991 | 117.995 | 28.373 | 0.000 | 95.950 | 135.082 | 39.132 | 239.970 |
| Acousticness | 62,204 | 0.363 | 0.286 | 0.313 | 0.000 | 0.067 | 0.633 | 0.566 | 0.996 |
| Loudness (dB) | 62,204 | -8.945 | -7.505 | 5.333 | -60.000 | -10.720 | -5.454 | 5.266 | 1.233 |
| Energy | 62,204 | 0.603 | 0.639 | 0.243 | 0.000 | 0.440 | 0.803 | 0.363 | 1.000 |
| Danceability | 62,204 | 0.598 | 0.631 | 0.182 | 0.000 | 0.498 | 0.730 | 0.232 | 0.986 |
| Valence | 62,204 | 0.496 | 0.508 | 0.262 | 0.000 | 0.293 | 0.710 | 0.417 | 0.995 |
| Speechiness | 62,204 | 0.088 | 0.049 | 0.112 | 0.000 | 0.037 | 0.089 | 0.052 | 0.959 |
| Instrumentalness | 62,204 | 0.147 | 0.000 | 0.307 | 0.000 | 0.000 | 0.015 | 0.015 | 0.999 |
| Liveness | 62,204 | 0.195 | 0.125 | 0.170 | 0.000 | 0.093 | 0.243 | 0.150 | 0.998 |

### Distribution shapes, concentration, and potential outliers

The chart interpretations describe a distribution as right-skewed when sample skewness is above 0.5, left-skewed when it is below -0.5, and roughly symmetric when it falls between those thresholds. The concentration interval below is the most populated histogram bin used for the chart. Potential outliers are values beyond the 1.5 × IQR fences; these are statistical flags, not proof of an error, and none were automatically removed.

| Variable | Observed shape | Most populated histogram interval (track count) | Potential IQR outliers |
|---|---|---|---:|
| Popularity | Right-skewed | 0.00–4.65 (28,102) | 1,115 (1.79%) |
| Duration (minutes) | Right-skewed | 2.26–4.44 (34,364) | 2,272 (3.65%) |
| Tempo | Roughly symmetric by the stated rule | 123.41–130.27 BPM (7,813) | 377 (0.61%) |
| Acousticness | Roughly symmetric by the stated rule | 0.00–0.03 (10,547) | 0 (0.00%) |
| Loudness | Left-skewed | -7.51 to -5.77 dB (13,279) | 4,021 (6.46%) |
| Energy | Left-skewed | 0.80–0.83 (3,359) | 0 (0.00%) |
| Danceability | Left-skewed | 0.69–0.72 (5,571) | 1,315 (2.11%) |
| Valence | Roughly symmetric by the stated rule | 0.03–0.07 (3,815) | 0 (0.00%) |
| Speechiness | Right-skewed | 0.03–0.06 (31,844) | 7,322 (11.77%) |
| Instrumentalness | Right-skewed | 0.00–0.03 (47,866) | 14,172 (22.78%) |
| Liveness | Right-skewed | 0.10–0.13 (14,877) | 4,184 (6.73%) |

Popularity has a mean of **15.358** and median of **7.000**; its middle half ranges from **Q1 = 0** to **Q3 = 26**. The right-skewed distribution and the largest histogram bin at 0.00–4.65 show that many records have low popularity scores in this dataset. These scores are not stream counts or listener counts.

Duration has a median of **3.939 minutes** and an IQR from **3.204 to 4.772 minutes**. Its most populated interval is 2.26–4.44 minutes, while its maximum is 76.358 minutes. The histogram and boxplot show a long upper tail; the IQR rule flags 2,272 records as potential outliers. Those flags alone do not establish whether any track duration is erroneous.

Energy's modal histogram interval is **0.80–0.83**, containing **3,359** tracks. This is an estimate from the most populated of **30 equal-width histogram bins** over the observed 0–1 energy range; it is not an exact decimal mode.

More generally, the charts show right-skewed distributions for popularity, duration, speechiness, instrumentalness, and liveness; left-skewed distributions for loudness, energy, and danceability; and roughly symmetric distributions by the notebook's stated skewness rule for tempo, acousticness, and valence. Instrumentalness is concentrated near zero (median rounds to 0.000 and Q3 is 0.015), and it has the largest number of IQR-flagged values. The flags identify observations to review, not measurements to discard automatically.

## 5. Categorical Univariate Analysis

The frequency tables below use valid non-missing observations as the percentage denominator. Missing values are listed separately. Key codes are treated as categories and kept in numerical order; mode is labelled 0 = Minor and 1 = Major; time-signature values are category labels, not a continuous scale.

### Key code frequency

| Key code | Frequency | Percentage |
|---:|---:|---:|
| 0 | 8,101 | 13.02% |
| 1 | 5,744 | 9.23% |
| 2 | 6,832 | 10.98% |
| 3 | 1,636 | 2.63% |
| 4 | 4,879 | 7.84% |
| 5 | 6,411 | 10.31% |
| 6 | 3,655 | 5.88% |
| 7 | 6,956 | 11.18% |
| 8 | 3,735 | 6.00% |
| 9 | 5,862 | 9.42% |
| 10 | 3,920 | 6.30% |
| 11 | 4,473 | 7.19% |

Among the observed key codes, **0** is most frequent (8,101; 13.02%) and **3** least frequent (1,636; 2.63%). The codes describe category counts; their numeric labels are not a magnitude scale.

### Mode frequency

| Mode | Frequency | Percentage |
|---|---:|---:|
| Minor (0) | 25,693 | 41.30% |
| Major (1) | 36,511 | 58.70% |

**Major** is more frequent than Minor in this dataset. This describes the mix of track rows, not a listener preference or a reason for popularity.

### Time-signature frequency

| Time-signature code | Frequency | Percentage |
|---:|---:|---:|
| 0 | 23 | 0.04% |
| 1 | 856 | 1.38% |
| 3 | 7,065 | 11.36% |
| 4 | 53,260 | 85.62% |
| 5 | 1,000 | 1.61% |

Code **4** is the most common observed time-signature category (53,260; 85.62%). Code **0** is least common (23; 0.04%). These are category-code frequencies; no continuous trend is inferred from the codes.

### Language frequency

| Language label | Frequency | Percentage |
|---|---:|---:|
| English | 23,389 | 37.58% |
| Unknown | 13,005 | 20.90% |
| Tamil | 12,609 | 20.26% |
| Korean | 6,893 | 11.08% |
| Hindi | 5,740 | 9.22% |
| Telugu | 321 | 0.52% |
| Malayalam | 282 | 0.45% |

English is the most frequent observed label; Malayalam is the least frequent. **Unknown** is present as a literal detected-language label and is included among the 62,239 valid language observations. It is not treated as a missing value. No `Other` group was needed because all seven observed labels fit in the requested top-ten display.

Missing-value counts are **35** for key, **35** for mode, **35** for time signature, and **0** for language. The three numeric-code measurements have 62,204 valid observations each; language has 62,239.

## 6. Key Findings

### Observations supported by these univariate results

- The popularity distribution is right-skewed: the median is 7.000, compared with a mean of 15.358, and its most populated histogram interval is 0.00–4.65.
- The middle half of track durations is approximately 3.204–4.772 minutes, with a right tail extending to the observed maximum of 76.358 minutes.
- The observed mode mix contains more Major than Minor track rows, and time-signature code 4 accounts for 85.62% of valid time-signature observations.
- English is the largest language category in this file; Unknown is also a substantial recorded label at 20.90%.
- Instrumentalness and speechiness have right-skewed distributions and the largest IQR-flagged shares among the variables analyzed (22.78% and 11.77%, respectively).

### What these results do not establish

These are descriptive observations about this dataset. They do not explain why a track has a particular popularity score, establish listener preference, or show cause and effect. Testing associations between popularity and other variables would require a separate analysis stage.

## 7. Limitations

- Univariate summaries describe one variable at a time. They do not measure relationships or control for other factors.
- Frequency represents track rows in this CSV, not streams, unique listeners, market share, or artist success. The same caution applies to the optional top-artist chart: it counts exact artist-name labels per track row.
- The dataset is a supplied collection of tracks and may not represent every Spotify track. Its results should not be generalized beyond its coverage without further evidence.
- Sentinel replacement leaves 420 cells missing in 35 retained records. Consequently, each affected numerical or categorical variable has 35 fewer valid observations; no values were imputed.
- The language field includes an `Unknown` label. The univariate report can count that label but cannot infer the language for those tracks.
- The 1.5 × IQR rule identifies potential outliers relative to each variable's distribution. It does not prove an error, and the analysis did not remove flagged observations.

## 8. Conclusion

Member 1's analysis verifies the documented data-quality operations and summarizes the distributions of 11 numerical and four categorical variables in the cleaned dataset. Popularity and duration are right-skewed, while instrumentalness is concentrated near zero. Major mode, time-signature code 4, and English are the most frequent categories in their respective tables; Unknown remains an observed language label. These findings provide a descriptive profile of the supplied track records while leaving causal, comparative, and relationship questions for later analysis.

---

**Verification sources:** `notebooks/Member1_Working.ipynb`, `outputs/tables/numerical_summary_statistics.csv`, `outputs/tables/key_frequency.csv`, `outputs/tables/mode_frequency.csv`, `outputs/tables/time_signature_frequency.csv`, `outputs/tables/language_frequency.csv`, and `outputs/tables/categorical_missing_summary.csv`.
