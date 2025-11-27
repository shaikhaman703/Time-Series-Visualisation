import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import the data from medical_examination.csv and assign it to the df variable.
df = pd.read_csv("medical_examination.csv")


def add_overweight_and_normalize(dataframe):
    # 1) Add an overweight column to the data.
    # BMI = weight(kg) / (height(m))^2
    bmi = dataframe["weight"] / ((dataframe["height"] / 100) ** 2)
    dataframe["overweight"] = (bmi > 25).astype(int)

    # 2) Normalize data by making 0 always good and 1 always bad for cholesterol & gluc
    # If the value of cholesterol or gluc is 1, set to 0. If >1 set to 1.
    dataframe["cholesterol"] = (dataframe["cholesterol"] > 1).astype(int)
    dataframe["gluc"] = (dataframe["gluc"] > 1).astype(int)

    return dataframe


df = add_overweight_and_normalize(df)


def draw_cat_plot():
    # 3) Create a DataFrame for the cat plot using pd.melt with values from
    # cholesterol, gluc, smoke, alco, active, and overweight in the df_cat variable.
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    )

    # 4) Group and reformat the data in df_cat to split it by cardio. Show the counts of each feature.
    # The seaborn catplot with kind='count' can do counting automatically; tests/projects often expect
    # the melted format with a column named 'variable' and 'value' and 'cardio' so we keep that.
    # But some solutions create a grouped frame; here we keep the melted frame and let sns.catplot count.

    # 5) Draw the categorical plot using sns.catplot()
    catplot = sns.catplot(
        data=df_cat,
        kind="count",
        x="variable",
        hue="value",
        col="cardio",
    )

    # 6) Get the figure for the output and store it in the fig variable.
    fig = catplot.fig

    # Do not modify the next two lines (here for compatibility with automated checks).
    fig.savefig("catplot.png")
    return fig


def draw_heat_map():
    # 7) Clean the data in the df_heat variable by filtering out the incorrect segments:
    df_heat = df.copy()

    # Keep rows where diastolic <= systolic
    df_heat = df_heat[df_heat["ap_lo"] <= df_heat["ap_hi"]]

    # Keep height between 2.5th and 97.5th percentiles
    height_low = df_heat["height"].quantile(0.025)
    height_high = df_heat["height"].quantile(0.975)
    df_heat = df_heat[(df_heat["height"] >= height_low) & (df_heat["height"] <= height_high)]

    # Keep weight between 2.5th and 97.5th percentiles
    weight_low = df_heat["weight"].quantile(0.025)
    weight_high = df_heat["weight"].quantile(0.975)
    df_heat = df_heat[(df_heat["weight"] >= weight_low) & (df_heat["weight"] <= weight_high)]

    # 8) Calculate the correlation matrix and store it in the corr variable.
    corr = df_heat.corr()

    # 9) Generate a mask for the upper triangle and store it in the mask variable.
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 10) Set up the matplotlib figure.
    fig, ax = plt.subplots(figsize=(12, 10))

    # 11) Draw the heatmap with sns.heatmap()
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        linewidths=0.5,
        ax=ax,
        square=True,
        cbar_kws={"shrink": 0.5},
        vmin=-0.1,
        vmax=0.25,
        cmap="coolwarm",
    )

    # Do not modify the next two lines (here for compatibility with automated checks).
    fig.savefig("heatmap.png")
    return fig


# If this script is run directly, produce the two plots and save them.
if __name__ == "__main__":
    draw_cat_plot()
    draw_heat_map()