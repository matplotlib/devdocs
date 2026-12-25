import matplotlib.pyplot as plt

fig, axs = plt.subplots(2, 2, layout='constrained')
for ax in axs[:, 0]:
    ax.set_yticks([0, 1], ['low value', 'high value'])
for ax in axs[1, :]:
    ax.set_xticks([0, 1], ['first', 'second'], rotation=90)
fig.supxlabel('centered on the Axes', relative_to='axes')
fig.supylabel('centered on the Axes', relative_to='axes')