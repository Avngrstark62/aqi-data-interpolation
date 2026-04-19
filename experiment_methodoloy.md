Methodology Design for Delhi AQI Interpolation Experiments
To validate the key findings, we will design a multi-scale spatio-temporal interpolation experiment using the Delhi AQI data (39 stations, hourly 2017–2023). The goal is to compare methods across different spatial and temporal resolutions, demonstrating how scale affects accuracy. Our plan covers: data preprocessing, spatial/temporal sampling scenarios, chosen methods, evaluation metrics, and expected analysis. All steps follow best practices from the literature
.

Data Inventory & Preprocessing: We begin by loading the complete AQI time series (all stations, all hours). We will check for missing or erroneous values (e.g. sensor downtime) and handle them appropriately (e.g. imputation or removal). According to Li & Heap, understanding data quality and distribution is crucial before interpolation
. We will compute basic stats (min/max/mean) and visualize station locations to confirm coverage. If missingness is significant, we’ll use spatio-temporal gap-filling (e.g. temporal interpolation at each station) as a preprocessing step.

Spatial Sampling Scenarios: We will create multiple spatial resolutions by sub-sampling the station network. For example:

Full density: all 39 stations (dense network).
Medium density: randomly remove ~30–50% of stations.
Low density: use only ~25% of stations (sparse network).
These simulate coarse vs. fine spatial sampling. We’ll also test clustered vs. uniform sampling (e.g. remove entire clusters of stations vs random drop) to see spatial distribution effects. As noted by Li & Heap, “spatial scale, relative spatial density and distribution of samples can be determinant factors on the performance of…interpolation”
, so varying density is critical. We will document each scenario’s station count and spacing.
Temporal Sampling Scenarios: We will also vary temporal scale. Starting with the original hourly data, we will create aggregated versions, for example:

Hourly (fine): use raw hourly values.
Daily (coarse): compute daily average AQI at each station.
Monthly or Seasonal: possibly aggregate further if needed.
This tests how temporal resolution affects interpolation. As found in comparative studies
, IDW and other methods can perform very differently at daily vs. seasonal scales. We will ensure that, for each temporal resolution, spatial interpolation still uses matching timestamps (e.g., we only interpolate daily fields when using daily data).
Interpolation Methods: We will implement a core set of methods in each spatial-temporal scenario:

Inverse Distance Weighting (IDW): a simple deterministic interpolator.
Spline (e.g. thin-plate): another deterministic approach.
Ordinary/Universal Kriging: the geostatistical standard (point-based Kriging with variogram modeling).
Spatio-Temporal Kriging (STK): if feasible, we will test a basic separable spatio-temporal Kriging (e.g. treat time as another dimension, or use cokriging with time).
Hybrid methods: e.g. Regression Kriging using auxiliary covariates (e.g. elevation or traffic).
Machine Learning (ML) approaches:
Random Forest Spatial Interpolation (RF-RSI): train a Random Forest on station AQI with latitude/longitude (and possibly time-of-day, season) as features. RF is known to handle non-linearities and often outperforms classical methods when enough data is available
.
Geo-LSTM or DeepKriging: if time permits, prototype a spatio-temporal neural approach. At minimum, mention using architectures like an LSTM per station or DeepKriging as in recent literature (e.g. Jeong et al., 2025).
We will keep the number of methods manageable (1–2 per category) to limit experimentation load. For example, one might compare IDW vs. Kriging vs. RF vs. a simple neural net. Each method will be implemented using standard tools (e.g. R’s gstat or Python’s pykrige for Kriging; scikit-learn or TensorFlow for ML).

Experimental Setup:

Train/Test Splits: We will use cross-validation to evaluate accuracy. The standard approach is leave-one-out cross-validation (LOOCV) across stations (i.e. omit one station’s time series, interpolate its values from the remaining data, and compute error)
. Alternatively, a k-fold spatial CV (e.g. hold out 20% of stations) can be used. LOOCV is common in interpolation studies
. We may also use time-based CV (e.g. train on one year, test on another) to test temporal generalization.
Evaluation Metrics: We will compute error metrics like RMSE and MAE between predicted and observed AQI at test stations. Correlation or R² can be included. Relative/normalized errors (e.g. NRMSE) may also be used so comparisons across scales are fair
. We will record errors for each combination of method, spatial scenario, and temporal resolution.
Hyperparameter Tuning: For methods with parameters (IDW power, Kriging variogram range, RF tree count/depth, LSTM settings), we will optimize on a validation set or via CV. For instance, we might pick the IDW power that minimizes RMSE under cross-validation
.
Analysis Plan: With the results, we will analyze how scale affects performance. For example, we expect (and will verify) that: more dense spatial sampling (more stations) yields lower errors for all methods
, whereas sparse sampling increases errors and may change the ranking of methods. We will plot error vs. station density (like the synthetic example below) and error vs. temporal aggregation level. We also expect, based on literature, that RF (machine learning) may outperform IDW/Kriging when data are abundant
, but that with extremely sparse data (coarse scale) simpler methods like optimally tuned IDW might sometimes match or beat Kriging
. The outcome plots will include:

Error curves for each method vs. number of stations (or fraction of data used).
Error curves vs. temporal aggregation (hourly vs daily).
Maps or time series for illustrative cases (e.g. interpolated AQI maps under different resolutions).
For example, in a small test we found RMSE decreasing as training fraction increased (see figure below), illustrating the density effect on error:


In summary, this design will thoroughly test each method under varying spatial density and temporal resolution, mirroring the “scale” effects described by Li & Heap
 and others
. We will ensure reproducibility by scripting the entire pipeline (e.g. with Python notebooks using gstat, scikit-learn, etc.). The final analysis will tie back to the literature: e.g. citing how our findings (say, RF outperforming Kriging at full scale) match Kim et al. (2022)
, or how IDW’s relative performance degrades with data sparsity
.

Summary of Steps:

Data prep: Load 2017–2023 hourly AQI; clean missing values.
Spatial scenarios: Define subsets of stations (100%, 50%, 25%).
Temporal scenarios: Define hourly vs. aggregated (daily) datasets.
Run methods: For each scenario, apply IDW, Kriging, RF, (etc.) to predict held-out data.
Evaluate: Use LOOCV to compute RMSE/MAE for each method×scenario.
Analyze: Plot and interpret the trends, highlighting scale effects.
This multi-case experiment will verify the insights from the literature: that interpolation accuracy is strongly controlled by sample density and scale
, and that modern ML methods can excel given sufficient data
. The design is comprehensive yet focused on the early (theoretical) sections of our outline.
