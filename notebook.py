import marimo

__generated_with = "0.9.0"
app = marimo.App()


@app.cell
def _():
    import csv
    sample = [
        {"item": "Kardus", "qty": 20},
        {"item": "Lakban", "qty": 15},
    ]
    total_qty = sum(r["qty"] for r in sample)
    return csv, sample, total_qty


@app.cell
def _(total_qty):
    print("Total qty:", total_qty)
    return


if __name__ == "__main__":
    app.run()
