import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import pandas as pd
    import numpy as np
    import plotly.express as px

    return pd, px


@app.cell
def _(pd):
    data = pd.read_csv("penguins.csv") # load full data
    data
    return (data,)


@app.cell
def _(data):
    # For KNN on (bill_length, body_mass) -> species, extract the two columns
    knndata = data[["species", "bill_length_mm", "body_mass_g"]].dropna()
    return (knndata,)


@app.cell
def _(knndata):
    knndata
    return


@app.cell
def _(knndata, px):
    scatter = px.scatter(knndata, x="bill_length_mm", y="body_mass_g", color="species")
    scatter.show()
    return


@app.cell
def _(knndata):
    def sorted_distances(bill_length, body_mass):
        dist = ((knndata["bill_length_mm"] - bill_length)**2 + (knndata["body_mass_g"] - body_mass)**2)**0.5
        temp = knndata
        temp["distance"] = ((knndata["bill_length_mm"] - bill_length)**2 + (knndata["body_mass_g"] - body_mass)**2)**0.5
        temp.sort_values("distance", inplace=True)
        # dist.reset_index(drop=True, inplace=True)
        return temp
    

    return (sorted_distances,)


@app.cell
def _(sorted_distances):
    (sorted_distances(45, 4500).iloc[0:5]) # list of distances from (45, 4500), sorted in increasing order
    return


@app.cell
def _(sorted_distances):
    def prob(K, bill_length, body_mass):
        distances = sorted_distances(bill_length, body_mass).iloc[0:K]
        probs = {species: distances.value_counts("species")[species]/K for species in distances["species"].unique().tolist()}
        return probs
    

    return (prob,)


@app.cell
def _(prob):
    prob(4, 45, 4500)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
