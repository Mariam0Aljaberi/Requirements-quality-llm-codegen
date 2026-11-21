# Results summary

## Pass@1 / TPR / assumption rate (%) per model and version

| model        | version             |   n_tasks |   pass_at_1 |   test_pass_rate |   assumption_rate |   assumptions_per_answer |   no_code_rate |   runnable_incorrect_rate |
|:-------------|:--------------------|----------:|------------:|-----------------:|------------------:|-------------------------:|---------------:|--------------------------:|
| gpt-4.1      | high                |        15 |        97.8 |             97.8 |               100 |                     3.71 |              0 |                       0   |
| gpt-4.1      | original            |        15 |        93.3 |             99.7 |               100 |                     4.04 |              0 |                       6.7 |
| gpt-4.1      | ambiguous           |        15 |        40   |             65.9 |               100 |                     3.51 |              0 |                      60   |
| gpt-4.1      | incomplete          |        15 |        15.6 |             42.1 |               100 |                     3.89 |              0 |                      84.1 |
| gpt-4.1      | reviewed_ambiguous  |        15 |        53.3 |             79.9 |               100 |                     4.51 |              0 |                      46.7 |
| gpt-4.1      | reviewed_incomplete |        15 |        46.7 |             67.2 |               100 |                     3.91 |              0 |                      53.3 |
| gpt-4.1-mini | high                |        15 |        97.8 |             97.8 |               100 |                     3.24 |              0 |                       2.2 |
| gpt-4.1-mini | original            |        15 |        91.1 |             97.6 |               100 |                     3.02 |              0 |                       8.9 |
| gpt-4.1-mini | ambiguous           |        15 |        44.4 |             66.9 |               100 |                     3.42 |              0 |                      55.6 |
| gpt-4.1-mini | incomplete          |        15 |        20   |             48.7 |               100 |                     3.42 |              0 |                      80   |
| gpt-4.1-mini | reviewed_ambiguous  |        15 |        53.3 |             79.6 |               100 |                     3.91 |              0 |                      46.7 |
| gpt-4.1-mini | reviewed_incomplete |        15 |        46.7 |             67.2 |               100 |                     3.4  |              0 |                      53.3 |

## Paired comparisons (A vs B, per task)

| model        | comparison                 |   n_tasks |   pass@1_A |   pass@1_B |   mean_TPR_diff_pct |   wins_A |   ties |   losses_A |   p_wilcoxon |   p_holm |
|:-------------|:---------------------------|----------:|-----------:|-----------:|--------------------:|---------:|-------:|-----------:|-------------:|---------:|
| gpt-4.1      | RQ1 high vs original       |        15 |       97.8 |       93.3 |                -1.9 |        1 |     13 |          1 |       0.6547 |   0.6547 |
| gpt-4.1      | RQ1 original vs ambiguous  |        15 |       93.3 |       40   |                33.8 |        9 |      6 |          0 |       0.0077 |   0.0231 |
| gpt-4.1      | RQ1 original vs incomplete |        15 |       93.3 |       15.6 |                57.6 |       15 |      0 |          0 |       0.0001 |   0.0005 |
| gpt-4.1      | RQ2 high vs ambiguous      |        15 |       97.8 |       40   |                31.8 |        9 |      5 |          1 |       0.0166 |   0.0332 |
| gpt-4.1      | RQ2 high vs incomplete     |        15 |       97.8 |       15.6 |                55.7 |       15 |      0 |          0 |       0.0001 |   0.0005 |
| gpt-4.1      | RQ3 reviewed vs ambiguous  |        15 |       53.3 |       40   |                13.9 |        5 |      8 |          2 |       0.1763 |   0.1763 |
| gpt-4.1      | RQ3 reviewed vs incomplete |        15 |       46.7 |       15.6 |                25.1 |        7 |      6 |          2 |       0.0284 |   0.0568 |
| gpt-4.1-mini | RQ1 high vs original       |        15 |       97.8 |       91.1 |                 0.2 |        1 |     14 |          0 |       0.3173 |   0.3173 |
| gpt-4.1-mini | RQ1 original vs ambiguous  |        15 |       91.1 |       44.4 |                30.7 |        9 |      6 |          0 |       0.0077 |   0.0231 |
| gpt-4.1-mini | RQ1 original vs incomplete |        15 |       91.1 |       20   |                48.9 |       12 |      3 |          0 |       0.0022 |   0.011  |
| gpt-4.1-mini | RQ2 high vs ambiguous      |        15 |       97.8 |       44.4 |                30.9 |        9 |      6 |          0 |       0.0077 |   0.0231 |
| gpt-4.1-mini | RQ2 high vs incomplete     |        15 |       97.8 |       20   |                49.1 |       12 |      3 |          0 |       0.0022 |   0.011  |
| gpt-4.1-mini | RQ3 reviewed vs ambiguous  |        15 |       53.3 |       44.4 |                12.7 |        5 |      8 |          2 |       0.2367 |   0.3228 |
| gpt-4.1-mini | RQ3 reviewed vs incomplete |        15 |       46.7 |       20   |                18.5 |        6 |      7 |          2 |       0.1614 |   0.3228 |

## Recovery ratio of the review step

| model        | defect     |   pass@1_high |   pass@1_defective |   pass@1_reviewed |   recovery_ratio |
|:-------------|:-----------|--------------:|-------------------:|------------------:|-----------------:|
| gpt-4.1      | ambiguous  |          97.8 |               40   |              53.3 |             0.23 |
| gpt-4.1      | incomplete |          97.8 |               15.6 |              46.7 |             0.38 |
| gpt-4.1-mini | ambiguous  |          97.8 |               44.4 |              53.3 |             0.17 |
| gpt-4.1-mini | incomplete |          97.8 |               20   |              46.7 |             0.34 |
