import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

fig, axs = plt.subplots(1, 3, figsize=(6, 2), layout='constrained')
for ax, hatch in zip(axs, ['-', '_', '__']):
    ax.add_patch(Rectangle((0, 0), 1, 1, hatch=hatch, fill=False))
    ax.set_title(repr(hatch))
    ax.set_axis_off()