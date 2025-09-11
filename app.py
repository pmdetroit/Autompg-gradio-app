import gradio as gr
import pandas as pd

# Load dataset packaged in the container
DF = pd.read_csv("auto-mpg.csv")


def filter_cylinders(cylinders: float):
    """Return rows matching the cylinder count."""
    try:
        cyl = int(cylinders)
    except (TypeError, ValueError):
        return DF
    return DF[DF["cylinders"] == cyl]


def build_interface():
    return gr.Interface(
        fn=filter_cylinders,
        inputs=gr.Number(label="Cylinders"),
        outputs=gr.Dataframe(),
        title="Auto MPG Dataset",
        description="Filter cars by cylinder count"
    )


if __name__ == "__main__":
    build_interface().launch()
