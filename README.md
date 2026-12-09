# Legged Robot Regression Analysis

Currently, legged robots often struggle the most with remaining balanced in unpredictable real-world environments. This study builds upon the new advancements in custom odometry for the Unitree Go1 robot that has been developed to combat the unreliable sensor data that can impact a legged robot’s stability. This project is in-progress and will be continuously updated.

## Methodology

Particularly, machine learning models for zero-moment point were used to try to represent and predict instability based on the robot's velocity, roll, pitch, and the environment the robot was in, using the recorded data from Ou’s improved robot.

Due to the limitations in the linear regression techniques, several machine learning models were introduced.

### Quantitative Results

Random Forest (RF) attained a high mean multiple R^2 value with approximately ~0.36±0.061, but was nearly identical to Ridge and Linear Regression which reached ~0.36±0.053 and ~0.36±0.054.

Additionally, to ensure results align with events, binary models were run to confirm the robot typically remained stable throughout all of the tests.

Among the binary models, RF scored the highest with a mean PR-AUC of ~0.109±0.022 relative to the baseline ~0.016 positive class ratio and a mean ROC-AUC of ~0.869. This is likely due to small sensor misreadings and rapid readjustments, but it also shows that there is much more improvement for the models.

However, the binary results are not useful for doing an overall prediction on a robot's instability due to the class imbalance from our data (it is unlikely that the robot ever fell throughout Ou's recordings, considering the robot remained stable across ~98.4% of the recordings).

### Visual Results

![Regression Model Comparisons](./images/regression_model_output.png)

![Binary/Classifier Model Comparisons](./images/binary_model_output.png)

Further plots and graphs can also be found in `images/data_plots.pdf`.

The interactive dashboard is also available [here](https://nathaniel-designs.github.io/legged-robot-regression-analysis/)

## Setup

In order to run the programs, please download the raw telemetry data and meshes here:

[Download raw telemetry data and meshes](https://drive.google.com/drive/folders/1-b6iYPl5ys0zUKxFf0gAWh1Oz2aTRBZB?usp=sharing)

### Telemetry Data and Meshes

1. Open the folders (`motorstate`, `highstate`, and `imu`).
2. Open each environment (`corridor`, `grass`, `indoor`, `parking`, `running`).
3. Place the `motorstate`, `highstate`, and `imu` folders back into their respective environment directories (e.g., `environments/corridor/`).
4. Run each notebook script and continue onto the modeling notebooks.
