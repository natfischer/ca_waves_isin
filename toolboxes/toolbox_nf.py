__author__ = "nfischer"
# %% importing
import numpy as np
import matplotlib as mpl
mpl.use("TkAgg")
import matplotlib.pyplot as plt
import os
import pandas as pd
import h5py
import scipy
from skimage import io
import upsetplot as upset

# function for saving data as HDF5 (stolen from David)
def save_hdf5(list_of_data_arrays, list_of_labels, new_directory: str, export_path: str, permission='a'):
  print('save data to ' + export_path)
  permission = permission
  with h5py.File(export_path, permission) as f:
      gr = f.create_group(new_directory)
      for i in range(len(list_of_data_arrays)):
          gr[list_of_labels[i]] = list_of_data_arrays[i]

# function to load an HDF5 file (stolen from David)
def load_hdf5(import_path: str):
  print('load from HDF5...')
  data_dict = {}
  f = h5py.File(import_path, 'r')
  for group in f.keys():
      print(group)
      data_dict[group] = {}
      for dset in f[group].keys():
          if group == "waves":
              data_dict[group][dset] = {}
              for ddset in f[group][dset].keys():
                  data_dict[group][dset][ddset] = f[group][dset][ddset][()]
          else:
              data_dict[group][dset] = f[group][dset][()]
  f.close()
  return data_dict

# load tif files
def read_tif(path: str):
  print("load tiff: " + path)
  img = io.imread(path)
  return np.array(img)

# Function to Plot UpSet Plot (Wave Screening)
def plot_upset(data_df, which_dead, dead_alive, plot_rel, colour=["#060606", "auto"]):
        # Pre Allocation
        memberships = []
        memberships_hatch = []
        combo_counts = {}
        combo_counts_hatch = {}

        # Filter Data
        filter_df = data_df[data_df[which_dead] == dead_alive]
        filter_df["wave_presence"] = pd.to_numeric(filter_df["wave_presence"], errors="coerce")
        filter_df = filter_df.dropna(subset=["wave_presence"])

        if len(filter_df) == 0:
            n = 1
        else:
            n = len(filter_df)

        # Make Categories for each fish
        for _, row in filter_df.iterrows():
            placeholder = []
            placeholder_hatch = []

            if row["amount_brain"] > 0:  # fish showed wave in brain generally
                placeholder.append("Brain")
                if row["dead_after_rec"] == 1:
                    placeholder_hatch.append("Brain")

            if row["amount_body"] > 0:  # fish showed wave in body generally
                placeholder.append("Body")
                if row["dead_after_rec"] == 1:
                    placeholder_hatch.append("Body")

            if row["amount_tail"] > 0:  # fish showed wave in tail generally
                placeholder.append("Tail")
                if row["dead_after_rec"] == 1:
                    placeholder_hatch.append("Tail")

            if len(placeholder) == 0:  # fish showed no wave
                placeholder.append("None")
                if row["dead_after_rec"] == 1:
                    placeholder_hatch.append("None")

            memberships.append(placeholder)  # categories
            memberships_hatch.append(placeholder_hatch)

        valid_combinations = [("Brain",), ("Body",), ("Tail",), ("None",),
                              ("Brain", "Body"), ("Brain", "Tail"), ("Body", "Tail"), ("Brain", "Body", "Tail")]

        for combo in valid_combinations:
            combo_counts[combo] = 0
            combo_counts_hatch[combo] = 0

        # Count the fish with each desired wave combination
        # iterate over each fish
        for _, value in enumerate(memberships):
            active = tuple(value)

            if active in combo_counts:
                combo_counts[active] += 1

        clean_memberships = list(combo_counts.keys())
        clean_values = list(combo_counts.values())

        # Do the same for the hatches
        # iterate over each fish
        for _, value in enumerate(memberships_hatch):
            active = tuple(value)

            if active in combo_counts_hatch:
                combo_counts_hatch[active] += 1

        clean_memberships_hatch = list(combo_counts_hatch.keys())
        clean_values_hatch = list(combo_counts_hatch.values())

        # apply multi-indexing
        wave_cats2 = upset.from_memberships(clean_memberships, data=clean_values)
        wave_cats2_hatch = upset.from_memberships(clean_memberships_hatch, data=clean_values_hatch)

        # Adjust order of categories
        wave_cats2 = wave_cats2.reorder_levels(order=["Brain", "Body", "Tail", "None"])
        wave_cats2_hatch = wave_cats2_hatch.reorder_levels(order=["Brain", "Body", "Tail", "None"])

        # Compute relative amounts if desired
        if plot_rel:
            wave_cats2 = wave_cats2 / n * 100
            wave_cats2_hatch = wave_cats2_hatch / n * 100

        # Create Upset Plot
        fig = plt.figure()
        fig.set_figheight(fig.get_figheight() * 0.5)
        fig.set_figwidth(fig.get_figwidth() * 0.8)
        wave_upset = upset.UpSet(wave_cats2, subset_size="sum", sort_categories_by="-input",
                                 include_empty_subsets=False, facecolor=colour[0], element_size=None,
                                 intersection_plot_elements=3)

        fig_upset = wave_upset.plot(fig=fig)

        # Adjust Plot
        if plot_rel:
            fig_upset["totals"].set_ylabel("Relative \nAmount \nof Fish [%]")
            fig_upset["intersections"].set_ylabel("Relative \nAmount \nof Fish [%]")
        else:
            fig_upset["totals"].set_ylabel("Number of Fish")
            fig_upset["intersections"].set_ylabel("Number of Fish")

        fig_upset["totals"].set_xlim(100, 0)
        fig_upset["intersections"].set_ylim(0, 100)
        fig_upset["matrix"].collections[0].set_sizes([60])  # default is 200 ._.

        # if to add hatches
        if which_dead == "dead_next_day" and dead_alive == 1:
            tot_ax = fig_upset["totals"]
            categories = ["None", "Tail", "Body", "Brain"]

            total_hatch = []

            for cat in categories:
                num = sum(cat in m for m in memberships_hatch)
                if plot_rel:
                    num = num / n * 100

                total_hatch.append(num)

            for patch, hatch_height in zip(tot_ax.patches, total_hatch):
                y = patch.get_y()

                tot_ax.barh(y + .25, height=.5, width=hatch_height, hatch="///", fill=False,
                            edgecolor="#2db52d", linewidth=.8, zorder=7)

            # Add hatches to vertical bars
            inter_ax = fig_upset["intersections"]

            vals_hatch = wave_cats2_hatch.values
            vals = wave_cats2.values
            idx = [3, 2, 1, 0, 6, 5, 4, 7]
            vals_hatch = vals_hatch[idx]
            vals = vals[idx]
            n = len(filter_df)
            if n > 0:
                for patch, hatch_height, height in zip(inter_ax.patches, vals_hatch, vals):
                    # add hatch
                    x = patch.get_x()
                    width = patch.get_width()

                    normal_bar = inter_ax.bar(x + .25, hatch_height, width=width/2, facecolor=colour[0], linewidth=.8, zorder=1)
                    hatch_bar = inter_ax.bar(x + .25, hatch_height, width=width, hatch="///", fill=False,
                                 edgecolor="#2db52d", linewidth=.8, zorder=10)

                    # add Wilson Confidence Intervals for Hatch
                    x_pos = patch.get_x() + patch.get_width() / 4
                    y = hatch_height
                    val = round(y / 100 * n)
                    ci_up, ci_low = Stats.calc_wilson_interval_95(self, val, n)
                    ci_up = ci_up * 100
                    ci_low = ci_low * 100
                    yerr = np.array([[max(0.0, y - ci_low)], [max(0.0, ci_up - y)]])
                    hatch_error = inter_ax.errorbar(x_pos, y, yerr=yerr, ecolor="#0e6b0e", elinewidth=1.5,
                                      capthick=1.5, fmt="none", barsabove=True, zorder=12)

                    # Add errorbar for normal bars
                    x_pos = patch.get_x() + 3 * (patch.get_width() / 4)
                    y = height
                    val = round(y / 100 * n)
                    ci_up, ci_low = Stats.calc_wilson_interval_95(self, val, n)
                    ci_up = ci_up * 100
                    ci_low = ci_low * 100
                    yerr = np.array([[max(0.0, y - ci_low)], [max(0.0, ci_up - y)]])
                    normal_error = inter_ax.errorbar(x_pos, y, yerr=yerr, ecolor=colour[1],
                                      elinewidth=1.5, capthick=1.5, fmt="none",
                                      barsabove=True, zorder=12)

                    inter_ax.legend([normal_bar, hatch_bar, normal_error],
                               ["Dead Next Day", "Dead Next Day & \nDead After Rec", "CI"], loc=2)

        elif which_dead == "dead_next_day" and dead_alive == 0:
            inter_ax = fig_upset["intersections"]
            vals = wave_cats2_hatch.values
            idx = [3, 2, 1, 0, 6, 5, 4, 7]
            vals = vals[idx]
            for patch, hatch_height in zip(inter_ax.patches, vals):
                # add hatch
                x = patch.get_x()
                width = patch.get_width()
                normal_bar = inter_ax.bar(x + .25, hatch_height, width=width / 2, facecolor=colour[0], linewidth=.8,
                                      zorder=1)

                # Add errorbar for normal bars
                x_pos = patch.get_x() + patch.get_width() / 2
                y = patch.get_height()
                val = round(y / 100 * n)
                ci_up, ci_low = calc_wilson_interval_95.calc_wilson_interval_95(val, n)
                ci_up = ci_up * 100
                ci_low = ci_low * 100
                yerr = np.array([[max(0.0, y - ci_low)], [max(0.0, ci_up - y)]])
                normal_error = inter_ax.errorbar(x_pos, y, yerr=yerr, ecolor=colour[1],
                                                 elinewidth=1.5, capthick=1.5, fmt="none",
                                                 barsabove=True, zorder=12)

                inter_ax.legend([normal_bar, normal_error], ["Alive Next Day", "CI"], loc=2)


        elif which_dead == "dead_combined":
            # Add Wilson Confidence Interval
            inter_ax = fig_upset["intersections"]
            n = len(filter_df)

            # get x location of each patch
            if n > 0:
                for _, patch in enumerate(fig_upset["intersections"].patches):
                    x_pos = patch.get_x() + patch.get_width() / 2
                    y = patch.get_height()
                    val = round(y / 100 * n)
                    ci_up, ci_low = calc_wilson_interval_95.calc_wilson_interval_95(val, n)
                    ci_up = ci_up * 100
                    ci_low = ci_low * 100
                    yerr = np.array([[max(0.0, y - ci_low)], [max(0.0, ci_up - y)]])
                    inter_ax.errorbar(x_pos, y, yerr=yerr, ecolor="magenta", elinewidth=2, capthick=2, fmt="none")

   return fig_upset, wave_upset, filter_df, wave_cats2

# Wilson Confidence Interval (credit to David)
# for mathematics: google "confidence interval proportion" :)
def calc_wilson_interval_95(k, n):
  p = k / n
  c = 1.96
  p_o = 1 / (1 + (c ** 2 / n)) * (
          p + (c ** 2 / (2 * n)) + c * math.sqrt(((p * (1 - p)) / n) + (c ** 2 / (4 * n ** 2))))
  p_u = 1 / (1 + (c ** 2 / n)) * (
          p + (c ** 2 / (2 * n)) - c * math.sqrt(((p * (1 - p)) / n) + (c ** 2 / (4 * n ** 2))))
  return p_o, p_u
