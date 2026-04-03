"""
Standard/Re-used plotting helpers.

"""

def place_panel_label(fig, ax,
                      label,
                      shx = -0.005,
                      shy = 0.008,
                      label_kwargs = {"fontsize" : 25,
                                      "va": "top",
                                      "ha": "right"}
                      ):
    """
    Placing label onto the panel.
    """
    x, y = ax.get_position().x0, ax.get_position().y1
    fig.text(x + shx, y + shy, label, **label_kwargs)