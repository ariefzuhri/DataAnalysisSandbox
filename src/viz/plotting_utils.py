import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DEFAULT_FIGSIZE = (10, 5)

DEFAULT_COLOR = "#564AFD"
GRAY = "#EFEFEF"

SUPTITLE_MEDIUM_SIZE = 18
TITLE_LARGE_SIZE = 52
TITLE_MEDIUM_SIZE = 16
LABEL_LARGE_SIZE = 36
LABEL_MEDIUM_SIZE = 12


def barplot(
    df: pd.DataFrame,
    x: str,
    y: str,
    *,
    hue: str | None = None,
    order=None,
    colors=None,
    ax=None,
    x_label: str | None = None,
    y_label: str | None = None,
    title: str | None = None,
    title_size: int = TITLE_MEDIUM_SIZE,
    label_size: int = LABEL_MEDIUM_SIZE,
    legend: bool = False,
    do_rotate: bool = False,
    inner_label: bool = False,
    invert: bool = False,
):
    if ax is None:
        ax = make_fig()

    sns.barplot(
        x=x,
        y=y,
        data=df,
        palette=colors,
        hue=hue,
        ax=ax,
        order=order,
        legend=legend,
    )

    if do_rotate:
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        
    if inner_label:
        if order is None:
            bar_categories = df[y].tolist()
        else:
            bar_categories = order
                
        for i, patch in enumerate(ax.patches):
            bar_y = patch.get_y()
            bar_height = patch.get_height()

            center_y = bar_y + bar_height / 2

            if i < len(bar_categories):
                label_text = bar_categories[i]
            else:
                continue

            bar_color = patch.get_facecolor()
            if (bar_color[0] + bar_color[1] + bar_color[2]) / 3 > 0.7:
                label_color = "black"
            else:
                label_color = "white"

            if not invert:
                x_position = 12
                ha = "left"
            else:
                x_position =  12
                ha = "right"

            ax.text(
                x=x_position,
                y=center_y,
                s=label_text,
                color=label_color,
                va="center",
                ha=ha,
                fontsize=label_size,
            )

        ax.set_yticklabels([])
        ax.tick_params(axis="y", length=0)

    if invert:
        ax.invert_xaxis()

    ax.set_title(title, fontsize=title_size)
    ax.set_xlabel(x_label, fontsize=label_size)
    if not inner_label:
        ax.set_ylabel(y_label, fontsize=label_size)
    else:
        ax.set_ylabel("")
    ax.tick_params(axis="both", labelsize=label_size)

    return ax


def lineplot(
    df: pd.DataFrame,
    x: str,
    y: str,
    *,
    ax=None,
    x_label: str | None = None,
    y_label: str | None = None,
    title: str | None = None,
    title_size: int = TITLE_MEDIUM_SIZE,
    label_size: int = LABEL_MEDIUM_SIZE,
    do_rotate: bool = False,
):
    if ax is None:
        ax = make_fig()

    ax.plot(df[x], df[y], marker="o", linewidth=2, color=DEFAULT_COLOR)

    if do_rotate:
        ax.tick_params(axis="x", rotation=45)

    ax.set_title(title, fontsize=title_size)
    ax.tick_params(axis="both", labelsize=label_size)
    ax.set_xlabel(x_label, fontsize=label_size)
    ax.set_ylabel(y_label, fontsize=label_size)

    return ax


def make_fig(figsize=DEFAULT_FIGSIZE):
    plt.figure(figsize=figsize)
    return plt.gca()
