This code is for numerical and perturbative analysis, of a perturbed infinite square well. For the perturbation we chose a quadratic potential which is centered on the center of the well.

We structured the program such that our constants and calculations are seperate, and we also put all of the plotting logic in one seperate file to keep each file shorter.

When the code is ran, the perturbations will be calculated and then graphed with matplotlib. These plots are also saved to a folder specified by `relativeOutputDirectory` in `settings.py`.