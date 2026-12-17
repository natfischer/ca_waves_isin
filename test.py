import upset
from scipy.stats import friedmanchisquare
from statsmodels.nonparametric.linbin import nobs
from upsetplot import from_indicators, UpSet

import toolboxes.toolbox_nf as nf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import h5py

from my_anaylsis import death_data

#mean trace

data_path = "A:\\shared\\iyorulmaz\\Calcium_Imaging_Aufnahmen\\Tiff\\single_fish\\single_fish_rec1_with_Ketamin\\"

file_name = "rec1_5_fish_50Vcm_4s_withketamine_2p5mm_fish4.tif"

# load single fish

rec = nf.read_tif(data_path + file_name)

mean_trace = np.zeros((900, 1)) #2D-Array (900 Zeile, 1 Spalte)

for i in range(rec.shape[0]): #rec.shape = gibt die Anzahl der Zeilen zurück = "900", range(900) = erzeugt Zahlen von 0 bis 899
    mean_trace[i] = np.mean(rec[i])

fig, axs = plt.subplots() #mehrere Diagramme in einer Abbildung darstellen
axs.plot(mean_trace)
plt.show()

plt.savefig("A:\\shared\\iyorulmaz\\figures\\test.png", dpi=300)

#CSV datei einlesen
import pandas as pd
death_data_wketamin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
death_data_woketamin = pd.read_csv("A:\\shared\\iyorulmaz\\screening_results_von_Natalie.csv", delimiter=';')

print(death_data_wketamin.head()) #liefert erste 5 Reihe raus
print(death_data_woketamin.head())

#Nur zwei Spalten von CSV einlesen
Auswahl = death_data_wketamin[["recording" , "dead_next_day"]]
print(Auswahl)

print(death_data_wketamin.iloc[:, 0]) # Alle Reihen aber mit bestimmter Spalte

#len() function returns the number of elements in the list.

#Hab zufälligerweise mean-wert von allen Recordings berechnet
import pandas as pd
death_data_wketamin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
group_all = death_data_wketamin.groupby("recording")["dead_next_day"].mean()*100
print(group_all)

#death_data_wketamin.shape -> (25,15) = 25 Reihen , 15 Spalten

#Loopen
import pandas as pd
import matplotlib.pyplot as plt
death_data_wketamin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

recording = death_data_wketamin["recording"]
for i in range(len(recording)): #len zählt wie viele unterschiedliche rec
    rec = recording.iloc[i] #greift aufs element position i
    data = death_data_wketamin[death_data_wketamin["recording"] == rec] # behält die zeilen, die True ist
    mortality =data["dead_next_day"].mean()*100
    print(rec,mortality)

# Boxplot nur Ketamin alle rec
import pandas as pd
import matplotlib.pyplot as plt
death_data_wketamin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
group_all = death_data_wketamin.groupby("recording")["dead_next_day"].mean()*100
print(group_all)

plt.boxplot(group_all)
plt.title('Mortalityrate with Ketamin')
plt.ylabel('Mortalityrate %')
plt.xlabel('Recordings')
plt.show()

# Boxplot w.Ketamin and wo.Ketamin next to each other alle rec
import pandas as pd
import matplotlib.pyplot as plt

death_data_wketamin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
death_data_woketamin =pd.read_csv("A:\\shared\\iyorulmaz\\screening_results_von_Natalie.csv" , delimiter=';')
group_keta = death_data_wketamin.groupby("recording")["dead_next_day"].mean()*100
group_noketa = death_data_woketamin.groupby("recording")["dead_next_day"].mean()*100
print(group_keta)
print(group_noketa)

plt.boxplot([group_keta, group_noketa], tick_labels = ['with Ketamin', 'Control'])
plt.title('Mortality rate with and without Ketamin')
plt.ylabel('Mortality [%]')
plt.show()   # wie viele aufnahmen   LARA UNd meine daten nebeneinader ? signifikant? statistischer test welcher? anhand mortalitätsrate

#mean trace
#load single fish
import toolboxes.toolbox_nf as nf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import h5py

data_path = "A:\\shared\\iyorulmaz\\Calcium_Imaging_Aufnahmen\\Tiff\\single_fish\\single_fish_rec2_with_Ketamin\\"
fiile_name = "rec2_5_fish_50Vcm_4s_withketamine_2p5mm_fish5.tif"
reec = nf.read_tif(data_path + fiile_name)

mean_trace = []
for im in reec:
    mean_trace.append(np.mean(im))

plt.figure()
plt.plot(mean_trace)
plt.xlabel('Frames')
plt.ylabel('mean fluorescence [a.u.]')
plt.show()

#load multiple fish
import toolboxes.toolbox_nf as nf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import h5py

data_path = "A:\\shared\\iyorulmaz\\Calcium_Imaging_Aufnahmen\\Tiff\\single_fish\\single_fish_rec14_with_Ketamin\\"
file_names = ["rec14_4_fish_50Vcm_4s_withketamine_2p5mm_fish1.tif",
             "rec14_4_fish_50Vcm_4s_withketamine_2p5mm_fish2.tif",
             "rec14_4_fish_50Vcm_4s_withketamine_2p5mm_fish3.tif",
             "rec14_4_fish_50Vcm_4s_withketamine_2p5mm_fish4.tif"]
            # "rec13_5_fish_50Vcm_4s_withketamine_2p5mm_fish5.tif"]

fs = 0.25 #[Hz] [fps] frame per second 900/3600 = 0,25 # sampling frequency # Alle 4 Sekunden ein Bild gemacht
mean_traces = []

for file in file_names:

    rec = nf.read_tif(data_path + file)
    mean_trace = []
    for im in rec:
        mean_trace.append(np.mean(im))

    mean_traces.append(np.array(mean_trace))

t = np.linspace(0, rec.shape[0]/fs,rec.shape[0]) / 60

plt.figure()
for trace, rec in zip(mean_traces, file_names):
    plt.plot(t, trace, label=rec) # fluo-werte gegen zeit
plt.xlabel('time [min]')
plt.ylabel('mean fluorescence [a.u.]') #arbitrary units
plt.legend()
plt.show()


#mean_trace = np.zeros((900, 1)) #2D-Array (900 Zeile, 1 Spalte) Gibt ein neues Array der angegebenen Form und des angegebenen Typs zurück, das mit Nullen gefüllt ist.

#for i in range(rec.shape[0]): #rec.shape = gibt die Anzahl der Zeilen zurück = "900", range(900) = erzeugt Zahlen von 0 bis 899
#    mean_trace[i] = np.mean(rec[i])

#fig, axs = plt.subplots() # Create a figure containing a single Axes
#axs.plot(mean_trace) #stellt die Werte als Graph dar
#plt.show()

#Tot und lebende Fische in einer Grafik
import toolboxes.toolbox_nf as nf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import h5py

#Pfad zum toten Fisch
tot_fish = "A:\\shared\\iyorulmaz\\Calcium_Imaging_Aufnahmen\\Tiff\\single_fish\\single_fish_rec4_with_Ketamin\\"
loc = "rec4_5_fish_50Vcm_4s_withketamine_2p5mm_fish5.tif"

#Pfad zum überlebten Fisch
überlebter_fisch = "A:\\shared\\iyorulmaz\\Calcium_Imaging_Aufnahmen\\Tiff\\single_fish\\single_fish_rec2_with_Ketamin\\"
loc1 = "rec2_5_fish_50Vcm_4s_withketamine_2p5mm_fish1.tif"

#Toter Fisch laden
rec = nf.read_tif(tot_fish + loc)

mean_trace_tot = []
for im in rec:
    mean_trace_tot.append(np.mean(im))

#Überlebender Fisch laden
rec = nf.read_tif(überlebter_fisch + loc1)

mean_trace_überlebend = []
for im in rec:
    mean_trace_überlebend.append(np.mean(im))

plt.figure()
plt.plot(mean_trace_tot , label = "Dead Fish")
plt.plot(mean_trace_überlebend , label = "Alive Fish")
plt.xlabel('Frames')
plt.ylabel('Mean fluorescence [a.u.]')
plt.legend()
plt.show()

#Boxplot Natalies, meine, laras nebeneinander alle rec

import pandas as pd
import matplotlib.pyplot as plt

death_data_natalie = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')
death_data_isin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
death_data_lara =pd.read_csv("A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv" , delimiter=';')
group_natalie = death_data_natalie.groupby("recording")["dead_next_day"].mean()*100
group_isin= death_data_isin.groupby("recording")["dead_next_day"].mean()*100
group_lara = death_data_lara.groupby("recording")["dead_next_day"].mean()*100

print(group_natalie)
print(group_isin)
print(group_lara)

plt.boxplot([group_natalie, group_isin, group_lara], tick_labels = ['Control Group (n = 14)', 'Isins Data with Ketamin (n = 11)', 'Laras Data with Ketamin (n = 6)'])
plt.title('Mortality rate')
plt.ylabel('Mortality [%]')
plt.show()

#mean trace
#CLOSEUP RECORDING
import toolboxes.toolbox_nf as nf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import h5py

data_path = "A:\\shared\\iyorulmaz\\Calcium_Imaging_Aufnahmen\\Tiff\\"
close_name = "rec12_1_fish_50Vcm_32s_withketamine_2p5mm_closeup.(green).tif"
aufnahme = nf.read_tif(data_path + close_name)

mean_trace = []
for im in aufnahme:
    mean_trace.append(np.mean(im))

plt.figure()
plt.plot(mean_trace)
plt.xlabel('Frames')
plt.ylabel('mean fluorescence [a.u.]')
plt.show()

#Boxplot Control, Tricain, Ketamin alle rec

import pandas as pd
import matplotlib.pyplot as plt

death_data_natalie = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')
death_data_marius = pd.read_csv("A:\\shared\\iyorulmaz\\tricaine.csv", delimiter=';')
death_data_isin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

group_natalie = death_data_natalie.groupby("recording")["dead_next_day"].mean()*100
group_marius = death_data_marius.groupby("recording")["dead_next_day"].mean()*100
group_isin = death_data_isin.groupby("recording")["dead_next_day"].mean()*100

print(group_natalie)
print(group_marius)
print(group_isin)

plt.boxplot([group_natalie, group_marius, group_isin], tick_labels = ['Control (n = 14)' , 'Tricain ( n = 12)' , 'Ketamin (n = 11)'])
plt.title('Mortality rate')
plt.ylabel('Mortality [%]')
plt.show()

#Boxplot Ketamin alle rec
import pandas as pd
import matplotlib.pyplot as plt

death_data_wketamin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

death_data_wketamin = death_data_wketamin.drop(index=[7, 11, 18, 24, 41, 42, 47, 59, 60, 67])

group_all = death_data_wketamin.groupby("recording")["dead_next_day"].mean()*100

plt.boxplot(
    group_all,
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.title("Mortalitätsrate mit Ketamin")
plt.ylabel("Mortalitätsrate [%]")
plt.xlabel("Ketamin (18 Recordings, 77 Fische)")
plt.xticks([])
plt.show()
median_wert = group_all.median()
print("Median:", median_wert, "%")

#Boxplot ketamin ab recording 7

import pandas as pd
import matplotlib.pyplot as plt

keta_box = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

keta_box = keta_box[keta_box["recording"] > 6]
keta_box = keta_box.drop(index=[41, 42, 47, 59, 60, 67])

group_box = keta_box.groupby("recording")["dead_next_day"].mean() * 100

plt.boxplot(
    group_box,
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.title("Mortalitätsrate mit Ketamin")
plt.ylabel("Mortalitätsrate [%]")
plt.xlabel("Ketamin (12 Recordings, 51 Fische)")
plt.xticks([])
plt.show()

median_wert = group_box.median()
print("Median:", median_wert, "%")

#Boxplot Control und Ketamin alle rec
import pandas as pd
import matplotlib.pyplot as plt

w_keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
o_keta = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')

w_keta = w_keta.drop(index=[7, 11, 18, 24, 41, 42, 47, 59, 60, 67])

wgroup_keta = w_keta.groupby("recording")["dead_next_day"].mean() * 100
ogroup_keta = o_keta.groupby("recording")["dead_next_day"].mean() * 100

plt.figure(figsize=(12, 6))

plt.boxplot(
    [ogroup_keta, wgroup_keta], tick_labels=[ "Control (n = 20 Recordings, 70 Fische)", "Ketamin (n = 18 Recordings, 77 Fische)"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.ylabel("Mortalitätsrate [%]")
plt.title("Mortalitätsrate von Kontroll- und Ketamingruppe")
plt.show()

print("Median Control:", ogroup_keta.median(), "%")
print("Median Ketamin:", wgroup_keta.median(), "%")

#Boxplot Control und Ketamingruppe nebeneinander ab rec7

import pandas as pd
import matplotlib.pyplot as plt

w_keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
o_keta = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')

w_keta = w_keta[w_keta["recording"] > 6]
w_keta = w_keta.drop(index=[41, 42, 47, 59, 60, 67])

wgroup_keta = w_keta.groupby("recording")["dead_next_day"].mean() * 100
ogroup_keta = o_keta.groupby("recording")["dead_next_day"].mean() * 100

plt.figure(figsize=(12, 6))

plt.boxplot(
    [ogroup_keta, wgroup_keta], tick_labels=[ "Control (n = 20 Recordings, 70 Fische)", "Ketamin (n = 12 Recordings, 51 Fische)"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.ylabel("Mortalitätsrate [%]")
plt.title("Mortalitätsrate von Kontroll- und Ketamingruppe")
plt.show()

print("Median Control:", ogroup_keta.median(), "%")
print("Median Ketamin:", wgroup_keta.median(), "%")

#Boxplot Control, Tricain, Ketamin alle rec

import pandas as pd
import matplotlib.pyplot as plt

death_data_natalie = pd.read_csv("A:\\shared\\iyorulmaz\\natalie_marius_ohneketa.csv", delimiter=';')
death_data_marius = pd.read_csv("A:\\shared\\iyorulmaz\\tricaine.csv", delimiter=';')
death_data_isin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

death_data_isin = death_data_isin.drop(index=[7, 11, 18, 24, 41, 42, 47, 59, 60, 67])

group_natalie = death_data_natalie.groupby("recording")["dead_next_day"].mean()*100
group_marius = death_data_marius.groupby("recording")["dead_next_day"].mean()*100
group_isin = death_data_isin.groupby("recording")["dead_next_day"].mean()*100

print(group_natalie)
print(group_marius)
print(group_isin)

plt.boxplot([group_natalie, group_marius, group_isin], tick_labels = ['Control (n = 20 Recordings 70 Fische)',
                                                                         'Tricain (n = 12 Recordings 53 Fische)',
                                                                         'Ketamin (n = 18 Recordings 77 Fische)'],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.title('Mortalitätsrate von Kontroll-, Tricain- und Ketamingruppe')
plt.ylabel('Mortality [%]')
plt.show()

print("Median Control:", group_natalie.median(), "%")
print("Median Tricaine:", group_marius.median(), "%")
print("Median Ketamin:", group_isin.median(), "%")

#Boxplot Control, Tricaine, Ketamin ab rec 7

import matplotlib.pyplot as plt
import pandas as pd

w_keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
control = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')
tricaine = pd.read_csv("A:\\shared\\iyorulmaz\\tricaine.csv" , delimiter=';')

w_keta = w_keta[w_keta["recording"] > 6]
w_keta = w_keta.drop(index=[41, 42, 47, 59, 60, 67])

wgroup_keta = w_keta.groupby("recording")["dead_next_day"].mean() * 100
controlgroup = control.groupby("recording")["dead_next_day"].mean() * 100
tricainegroup = tricaine.groupby("recording")["dead_next_day"].mean() * 100

plt.figure(figsize=(12, 6))

plt.boxplot(
    [controlgroup, tricainegroup, wgroup_keta], tick_labels=[ "Control (n = 20 Recordings, 70 Fische)",
                                                              "Tricaine (n = 12 Recordings, 53 Fische)",
                                                              "Ketamin (n = 12 Recordings, 51 Fische)"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.ylabel("Mortalitätsrate [%]")
plt.title("Mortalitätsrate von Kontroll-, Tricain- und Ketamingruppe")

plt.show()

print("Median Control:", controlgroup.median(), "%")
print("Median Tricaine:", tricainegroup.median(), "%")
print("Median Ketamin:", wgroup_keta.median(), "%")

#Boxplot Control Tricain Keta(Lara) Keta(Isin) alle rec
import matplotlib.pyplot as plt
import pandas as pd

w_keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
control = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')
tricaine = pd.read_csv("A:\\shared\\iyorulmaz\\tricaine.csv" , delimiter=';')
lara_keta =pd.read_csv("A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv" , delimiter=';')

w_keta = w_keta.drop(index=[7, 11, 18, 24, 41, 42, 47, 59, 60, 67])

wgroup_keta = w_keta.groupby("recording")["dead_next_day"].mean() * 100
controlgroup = control.groupby("recording")["dead_next_day"].mean() * 100
tricainegroup = tricaine.groupby("recording")["dead_next_day"].mean() * 100
laragroup = lara_keta.groupby("recording")["dead_next_day"].mean() * 100

plt.figure(figsize=(12, 6))
plt.boxplot(
    [controlgroup, tricainegroup, laragroup, wgroup_keta], tick_labels=["Control (n = 20 Recordings, 70 Fische)",
                                                               "Tricaine (n = 12 Recordings, 53 Fische",
                                                               "Ketamin(Lara) (n = 6 Recordings, 25 Fische)",
                                                               "Ketamin(Isin) (n = 18 Recordings, 77 Fische)"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.ylabel("Mortalitätsrate [%]")
plt.title("Mortalitätsrate von Kontroll-, Tricain- und Ketamingruppen")
plt.show()

print("Median Control:", controlgroup.median(), "%")
print("Median Tricaine:", tricainegroup.median(), "%")
print("Median Ketamin(Lara):", laragroup.median(), "%")
print("Median Ketamin(Isin):", wgroup_keta.median(), "%")

#Boxplot Control Tricaine Ketamin(Lara) Ketamin(Isin) ab 7
import matplotlib.pyplot as plt
import pandas as pd

w_keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
control = pd.read_csv("A:\\shared\\iyorulmaz\\nur_elektroschock.csv", delimiter=';')
tricaine = pd.read_csv("A:\\shared\\iyorulmaz\\tricaine.csv" , delimiter=';')
lara_keta =pd.read_csv("A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv" , delimiter=';')

w_keta = w_keta[w_keta["recording"] > 6]
w_keta = w_keta.drop(index=[41, 42, 47, 59, 60, 67])

wgroup_keta = w_keta.groupby("recording")["dead_next_day"].mean() * 100
controlgroup = control.groupby("recording")["dead_next_day"].mean() * 100
tricainegroup = tricaine.groupby("recording")["dead_next_day"].mean() * 100
laragroup = lara_keta.groupby("recording")["dead_next_day"].mean() * 100

plt.figure(figsize=(12, 6))
plt.boxplot(
    [controlgroup, tricainegroup, laragroup, wgroup_keta], tick_labels=["Control (n = 20 Recordings, 70 Fische)",
                                                                           "Tricaine (n = 12 Recordings, 53 Fische)",
                                                                           "Ketamin(Lara) (n = 6 Recordings, 25 Fische)",
                                                                           "Ketamin(Isin) (n = 12 Recordings, 51 Fische)"],
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", color="steelblue"),
    medianprops=dict(color="steelblue"),
    whiskerprops=dict(color="steelblue"),
    capprops=dict(color="steelblue"),
    flierprops=dict(markerfacecolor="lightblue",
                    markeredgecolor="steelblue"))

plt.ylabel("Mortalitätsrate [%]")
plt.title("Mortalitätsrate von Kontroll-, Tricain- und Ketamingruppen")
plt.show()

print("Median Control:", controlgroup.median(), "%")
print("Median Tricaine:", tricainegroup.median(), "%")
print("Median Ketamin(Lara):", laragroup.median(), "%")
print("Median Ketamin(Isin):", wgroup_keta.median(), "%")

#Friedman Test (Unterscheidet sich die Anzahl der Calciumwellen zwischen Tail, Brain und Body?)
from scipy import stats
import pandas as pd

wave = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

wave = wave[(wave["recording"] > 6)]
wave = wave.drop(index=[41, 42, 47, 59, 60, 67])
wave_fri = stats.friedmanchisquare(wave["amount_tail"],
                                   wave["amount_brain"],
                                   wave["amount_body"])
print(wave_fri)

# Wilcoxon Signed Rank Test (zwei verbundene Messungen miteinander vergleichen)
import pandas as pd
from scipy.stats import wilcoxon

reg = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
reg = reg[(reg["recording"] > 6)]
reg = reg.drop(index=[41, 42, 47, 59, 60, 67])

# Tail vs Brain
r1 = wilcoxon( reg["amount_tail"] - reg["amount_brain"])

# Tail vs Body
r2 = wilcoxon( reg["amount_tail"] - reg["amount_body"])

# Brain vs Body
r3 = wilcoxon( reg["amount_brain"] - reg["amount_body"])

print("Tail vs Brain:", r1)
print("Tail vs Body:", r2)
print("Brain vs Body:", r3)

# Mann Whitney U Test (Anzahl der Wellen - lebenden und verstorbenen Fische)
from scipy.stats import mannwhitneyu
import pandas as pd

whi = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
whi = whi[(whi["recording"] > 6)]
whi = whi.drop(index=[41, 42, 47, 59, 60, 67])

alive = whi[whi["dead_next_day"] == 0]
dead = whi[whi["dead_next_day"] == 1]

# Tail
u_tail = mannwhitneyu(alive["amount_tail"], dead["amount_tail"])

# Brain
u_brain = mannwhitneyu(alive["amount_brain"], dead["amount_brain"])

# Body
u_body = mannwhitneyu(alive["amount_body"], dead["amount_body"])

print("Tail:", u_tail)
print("Brain:", u_brain)
print("Body:", u_body)

#Mann Whitney U Test (meine Daten vs Laras Daten)
import pandas as pd
from scipy.stats import mannwhitneyu

isin = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
lara = pd.read_csv("A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv" , delimiter=';')

isin = isin[(isin["recording"] > 6)]
isin = isin.drop(index=[41, 42, 47, 59, 60, 67])

alive_isin = isin[isin["dead_next_day"] == 0]
dead_isin = isin[isin["dead_next_day"] == 1]

alive_lara = lara[lara["dead_next_day"] == 0]
dead_lara = lara[lara["dead_next_day"] == 1]

for region in ["amount_tail", "amount_brain", "amount_body"]:
    print(region)
    print("Isin:" , mannwhitneyu(alive_isin[region], dead_isin[region]).pvalue)
    print("Lara:" , mannwhitneyu(alive_lara[region], dead_lara[region]).pvalue)

# Fischer Exakt Test (Zusammenhang zw Auftreten von Wellen und dem Überlebensstatus)
import pandas as pd
from scipy.stats import fisher_exact

fi = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
fi = fi[(fi["recording"] > 6)]
fi = fi.drop(index=[41, 42, 47, 59, 60, 67])

# Alive und Dead
fi["survival"] = fi["dead_next_day"]

# Wave presence: 1 = min eine Welle, 0 = keine Welle
fi["wave"] = fi["wave_presence"] > 0

table = pd.crosstab(fi["dead_next_day"], fi["wave"])

print(table)

print(fisher_exact(table))

#Fischer Exact Test (meine Daten und Laras Daten)
import pandas as pd
from scipy.stats import fisher_exact

iy = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')
lu = pd.read_csv("A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv" , delimiter=';')

iy = iy[(iy["recording"] > 6)]
iy = iy.drop(index=[41, 42, 47, 59, 60, 67])

#Wellen vorhanden oder nicht
iy["wave"] = iy["wave_presence"] > 0
lu["wave"] = lu["wave_presence"] > 0

table_iy = pd.crosstab(iy["dead_next_day"], iy["wave"])
table_lu = pd.crosstab(lu["dead_next_day"], lu["wave"])

print("Isin:", fisher_exact(table_iy))
print("Lara:", fisher_exact(table_lu))


# UpSet-Plot - Dead (37 Fische)
import pandas as pd
import matplotlib.pyplot as plt
import upsetplot as upset

# CSV-Datei einlesen
data = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

# Nur tote Fische ab Recording 7
data = data[(data["recording"] > 6) & (data["dead_next_day"] == 1)]

# Bestimmte Zeilen entfernen
data = data.drop(index=[41, 42, 47, 59, 60, 67])

# Gewünschte Spalten
regions = data[["recording", "fish_number", "dead_next_day", "amount_tail", "amount_brain", "amount_body"]]

# Boolean
regions["Schwanz"] = regions["amount_tail"] > 0
regions["Gehirn"] = regions["amount_brain"] > 0
regions["Körper"] = regions["amount_body"] > 0

# Keine Welle
regions.loc[(regions["Schwanz"] == False) &
            (regions["Gehirn"] == False) &
            (regions["Körper"] == False), "keine Welle"] = True

# Daten auswählen
upset_data = regions[["keine Welle", "Körper", "Gehirn", "Schwanz"]]

#upset_data = upset.from_indicators(upset_data)
upset_data = upset.from_indicators(upset_data, data=pd.Series(100 / len(regions), index=regions.index))

# UpSet-Plot
plot_result = upset.UpSet(upset_data, subset_size="sum", sort_categories_by=None).plot()

plot_result["intersections"].set_ylim(0, 100)
plot_result["totals"].set_xlim(0, 100)
plot_result["intersections"].set_ylabel("Relativer Anteil der Fische [%]")
plot_result["totals"].set_xlabel("Gesamte Wahscheilichkeiten [%]")

plt.suptitle("Tote Fische")
plt.show()


#Upset-Plot - Alive (14 lebende Fische - nur der eine hat wellen gezeigt)
import matplotlib.pyplot as plt
import upsetplot as upset
import pandas as pd

data = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

# Nur lebende Fische ab Recording 7
data = data[(data["recording"] > 6) & (data["dead_next_day"] == 0)]

# Gewünschte Spalten
regions = data[["recording", "fish_number", "dead_next_day", "amount_tail", "amount_brain", "amount_body"]]

# Boolean
regions["Schwanz"] = regions["amount_tail"] > 0
regions["Gehirn"] = regions["amount_brain"] > 0
regions["Körper"] = regions["amount_body"] > 0

# Keine Welle
regions.loc[(regions["Schwanz"] == False) &
            (regions["Gehirn"] == False) &
            (regions["Körper"] == False), "keine Welle"] = True

# Daten auswählen
upset_data = regions[["keine Welle", "Körper", "Gehirn", "Schwanz"]]

#upset_data = upset.from_indicators(upset_data)
upset_data = upset.from_indicators(upset_data, data=pd.Series(100 / len(regions), index=regions.index))

# UpSet-Plot
plot_result = upset.UpSet(upset_data, subset_size="sum", sort_categories_by=None).plot()

plot_result["intersections"].set_ylim(0, 100)
plot_result["totals"].set_xlim(0, 100)
plot_result["intersections"].set_ylabel("Relativer Anteil der Fische [%]")
plot_result["totals"].set_xlabel("Gesamte Wahscheilichkeiten [%]")
plt.suptitle("Lebende Fische")
plt.show()

#Upsetplot alle rec
import matplotlib.pyplot as plt
import upsetplot as upset
import pandas as pd

# CSV-Datei einlesen
data = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

data = data[(data["recording"]> 0) & (data["dead_next_day"] == 1)]

# Bestimmte Zeilen entfernen
data = data.drop(index=[5, 9,14, 19, 41, 42, 47, 59, 60, 67])
# Gewünschte Spalten
regions = data[["recording", "fish_number", "dead_next_day", "amount_tail", "amount_brain", "amount_body"]]

# Boolean
regions["Schwanz"] = regions["amount_tail"] > 0
regions["Gehirn"] = regions["amount_brain"] > 0
regions["Körper"] = regions["amount_body"] > 0

# Keine Welle
regions.loc[(regions["Schwanz"] == False) &
            (regions["Gehirn"] == False) &
            (regions["Körper"] == False), "keine Welle"] = True

# Daten auswählen
upset_data = regions[["keine Welle", "Körper", "Gehirn", "Schwanz"]]

#upset_data = upset.from_indicators(upset_data)
upset_data = upset.from_indicators(upset_data, data=pd.Series(100 / len(regions), index=regions.index))

# UpSet-Plot
plot_result = upset.UpSet(upset_data, subset_size="sum", sort_categories_by=None).plot()

plot_result["intersections"].set_ylim(0, 100)
plot_result["totals"].set_xlim(0, 100)
plot_result["intersections"].set_ylabel("Relativer Anteil der Fische [%]")
plot_result["totals"].set_xlabel("Gesamte Wahscheilichkeiten [%]")

plt.suptitle("Tote Fische")
plt.show()

#Dead_combied
# UpSet-Plot - Dead (37 Fische)
import pandas as pd
import matplotlib.pyplot as plt
import upsetplot as upset

# CSV-Datei einlesen
data = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

# Nur tote Fische ab Recording 7
data = data[(data["recording"] > 0) & (data["dead_combined"] == 1)]

# Bestimmte Zeilen entfernen
data = data.drop(index=[7, 11, 18, 24, 42, 47, 59, 60, 67])

# Gewünschte Spalten
regions = data[["recording", "fish_number", "dead_combined", "amount_tail", "amount_brain", "amount_body"]]

# Boolean
regions["Schwanz"] = regions["amount_tail"] > 0
regions["Gehirn"] = regions["amount_brain"] > 0
regions["Körper"] = regions["amount_body"] > 0

# Keine Welle
regions.loc[(regions["Schwanz"] == False) &
            (regions["Gehirn"] == False) &
            (regions["Körper"] == False), "keine Welle"] = True

# Daten auswählen
upset_data = regions[["keine Welle", "Körper", "Gehirn", "Schwanz"]]

#upset_data = upset.from_indicators(upset_data)
upset_data = upset.from_indicators(upset_data, data=pd.Series(100 / len(regions), index=regions.index))

# UpSet-Plot
plot_result = upset.UpSet(upset_data, subset_size="sum", sort_categories_by=None).plot()

plot_result["intersections"].set_ylim(0, 100)
plot_result["totals"].set_xlim(0, 100)
plot_result["intersections"].set_ylabel("Relativer Anteil der Fische [%]")
plot_result["totals"].set_xlabel("Gesamte Wahscheilichkeiten [%]")

plt.suptitle("Tote Fische")
plt.show()

# Boxplot Wellentypen PINK ab rec 7

import pandas as pd
import matplotlib.pyplot as plt

wellen = pd.read_csv("A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv" , delimiter=';')

wellen = wellen[(wellen ["recording"] > 0)]

plt.boxplot([wellen["amount_tail"],
             wellen["amount_brain"],
             wellen["amount_body"]],
            tick_labels=["Schwanzwellen", "Hirnwellen", "Körperwellen"],
            patch_artist=True,
            boxprops=dict(facecolor="pink", color="deeppink"),
            medianprops=dict(color="deeppink"),
            whiskerprops=dict(color="deeppink"),
            capprops=dict(color="deeppink"),
            flierprops=dict(markerfacecolor="deeppink",
                            markeredgecolor="deeppink"))

plt.ylabel("Anzahl der Wellen")
plt.title("Verteilung der verschiedenen Wellentypen bei 25 Fischen")
plt.show()

# Boxplot Wellentypen PINK ab rec 7 tote fische

import pandas as pd
import matplotlib.pyplot as plt

wellen = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv" , delimiter=';')

wellen = wellen[(wellen ["recording"] > 6) & (wellen ["dead_next_day"] == 1)]
wellen = wellen.drop(index=[41, 42, 47, 59, 60, 67])

plt.boxplot([wellen["amount_tail"],
             wellen["amount_brain"],
             wellen["amount_body"]],
            tick_labels=["Schwanzwellen", "Hirnwellen", "Körperwellen"],
            patch_artist=True,
            boxprops=dict(facecolor="pink", color="deeppink"),
            medianprops=dict(color="deeppink"),
            whiskerprops=dict(color="deeppink"),
            capprops=dict(color="deeppink"),
            flierprops=dict(markerfacecolor="deeppink",
                            markeredgecolor="deeppink"))

plt.ylabel("Anzahl der Wellen pro Fisch")
plt.title("Verteilung der verschiedenen Wellentypen bei 37 verstorbenen Fischen")
plt.show()

# Boxplot Wellentypen PINK ab rec 7 überlebende fische

import pandas as pd
import matplotlib.pyplot as plt

wellen = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv" , delimiter=';')

wellen = wellen[(wellen ["recording"] > 6) & (wellen ["dead_next_day"] == 0)]
#wellen = wellen.drop(index=[41, 42, 47, 59, 60, 67])

plt.boxplot([wellen["amount_tail"],
             wellen["amount_brain"],
             wellen["amount_body"]],
            tick_labels=["Schwanzwellen", "Hirnwellen", "Körperwellen"],
            patch_artist=True,
            boxprops=dict(facecolor="pink", color="deeppink"),
            medianprops=dict(color="deeppink"),
            whiskerprops=dict(color="deeppink"),
            capprops=dict(color="deeppink"),
            flierprops=dict(markerfacecolor="deeppink",
                            markeredgecolor="deeppink"))

plt.ylabel("Anzahl der Wellen pro Fisch")
plt.title("Verteilung der verschiedenen Wellentypen bei 14 überlebenden Fischen")
plt.show()

# Boxplot Wellentypen PINK Controlgruppe verstorbene

import pandas as pd
import matplotlib.pyplot as plt

wellen = pd.read_csv("A:\\shared\\iyorulmaz\\Isin_ohneKeta.csv" , delimiter=';')

wellen = wellen[(wellen ["recording"] > 0) & (wellen ["dead_next_day"] == 1)]

plt.boxplot([wellen["amount_tail"],
             wellen["amount_brain"],
             wellen["amount_body"]],
            tick_labels=["Schwanzwellen", "Hirnwellen", "Körperwellen"],
            patch_artist=True,
            boxprops=dict(facecolor="pink", color="deeppink"),
            medianprops=dict(color="deeppink"),
            whiskerprops=dict(color="deeppink"),
            capprops=dict(color="deeppink"),
            flierprops=dict(markerfacecolor="deeppink",
                            markeredgecolor="deeppink"))

plt.ylabel("Anzahl der Wellen pro Fisch")
plt.title("Verteilung der verschiedenen Wellentypen bei 7 verstorbenen Fischen")
plt.show()

# Boxplot Wellentypen PINK Controlgruppe überlebende

import pandas as pd
import matplotlib.pyplot as plt

wellen = pd.read_csv("A:\\shared\\iyorulmaz\\Isin_ohneKeta.csv" , delimiter=';')

wellen = wellen[(wellen ["recording"] > 0) & (wellen ["dead_next_day"] == 0)]

plt.boxplot([wellen["amount_tail"],
             wellen["amount_brain"],
             wellen["amount_body"]],
            tick_labels=["Schwanzwellen", "Hirnwellen", "Körperwellen"],
            patch_artist=True,
            boxprops=dict(facecolor="pink", color="deeppink"),
            medianprops=dict(color="deeppink"),
            whiskerprops=dict(color="deeppink"),
            capprops=dict(color="deeppink"),
            flierprops=dict(markerfacecolor="deeppink",
                            markeredgecolor="deeppink"))

plt.ylabel("Anzahl der Wellen pro Fisch")
plt.title("Verteilung der verschiedenen Wellentypen bei 7 überlebenden Fischen")
plt.show()

#Boxplot mit Subgroups zu Wellentypen (tot und überlebende nedeneinander ab rec 7) = zwei getrennte Boxplot nebeneinander
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sub = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv" , delimiter=';')

#Daten auswählen
dead = sub[(sub["recording"] > 6) & (sub["dead_next_day"] == 1)]
alive = sub[(sub["recording"] > 6) & (sub["dead_next_day"] == 0)]

#Wellentypen
spalten = ["amount_tail" , "amount_brain", "amount_body"]
label = ["Schwanzwellen" , "Hirnwellen" , "Körperwellen"]

fig, axs = plt.subplots(1,2,figsize=(8,6), sharey=True)

#Überlebende Fische
axs[0].boxplot([alive[spalt] for spalt in spalten], patch_artist=True)
axs[0].set_xticklabels(label)
axs[0].set_title("Überlebende Fische (n = 14")

#Verstorbene Fische
axs[1].boxplot([dead[spalt] for spalt in spalten], patch_artist=True)
axs[1].set_xticklabels(label)
axs[1].set_title("Verstorbene Fische (n = 37")

axs[0].set_ylabel("Anzahl der Wellen pro Fisch")
plt.tight_layout()
plt.show()

#Seaborn Boxplot
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sub = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=';')

# Daten auswählen
sub = sub[sub["recording"] > 6]

# Überlebensstatus
sub["Überlebensstatus"] = ["Überlebend" if x == 0 else "Verstorben" for x in sub["dead_next_day"]]

# Boxplot benennen
plot_data = sub.melt(
    id_vars="Überlebensstatus",
    value_vars=["amount_tail", "amount_brain", "amount_body"],
    var_name="Wellentyp",
    value_name="Anzahl")

# Wellentypen umbenennen
plot_data["Wellentyp"] = plot_data["Wellentyp"].replace({
    "amount_tail": "Schwanzwelle",
    "amount_brain": "Hirnwelle",
    "amount_body": "Körperwelle"})

# Boxplot
sns.boxplot(data=plot_data, x="Wellentyp", y="Anzahl", hue="Überlebensstatus", palette=["deeppink" , "pink"])

plt.xlabel("Wellentyp")
plt.ylabel("Anzahl der Wellen pro Fisch")
plt.title("Verteilung der verschiedenen Wellentypen")

plt.show()

# Statistischer Test: Control vs. Ketamin(Isin)
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=";")

control = pd.read_csv( "A:\\shared\\iyorulmaz\\natalie_marius_ohneketa.csv", delimiter=";")

# Nur Recordings ab 7
keta = keta[keta["recording"] > 6]
control = control[control["recording"] > 6]

# Anzahl tote Fische
dead_ketamin = (keta["dead_next_day"] == 1).sum()
dead_control = (control["dead_next_day"] == 1).sum()

# Gesamtzahl der Fische
n_ketamin = len(keta)
n_control = len(control)

# Two-Proportion Z-Test
count = [dead_ketamin, dead_control]
nobs = [n_ketamin, n_control]

stat, pval = proportions_ztest(count, nobs)

print("Z-statistic:", stat)
print("p-value:", pval)

# Statistischer Test: Tricaine vs. Ketamin(Isin)
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=";")

tricain = pd.read_csv( "A:\\shared\\iyorulmaz\\tricaine.csv", delimiter=";")

# Nur Recordings ab 7
keta = keta[keta["recording"] > 6]
tricain = tricain[tricain["recording"] > 6]

# Anzahl tote Fische
dead_ketamin = (keta["dead_next_day"] == 1).sum()
dead_tricain = (tricain["dead_next_day"] == 1).sum()

# Gesamtzahl der Fische
n_ketamin = len(keta)
n_tricain = len(tricain)

# Two-Proportion Z-Test
count = [dead_ketamin, dead_tricain]
nobs = [n_ketamin, n_tricain]

stat, pval = proportions_ztest(count, nobs)

print("Z-statistic:", stat)
print("p-value:", pval)


# Statistischer Test: Ketamin(Lara) vs. Ketamin(Isin)
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

keta = pd.read_csv("A:\\shared\\iyorulmaz\\Isins_Excel_Chart.csv", delimiter=";")

ketam = pd.read_csv( "A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv", delimiter=";")

# Nur Recordings ab 7
keta = keta[keta["recording"] > 6]
ketam = ketam[ketam["recording"] > 6]

# Anzahl tote Fische
dead_ketamin = (keta["dead_next_day"] == 1).sum()
dead_ketam = (ketam["dead_next_day"] == 1).sum()

# Gesamtzahl der Fische
n_ketamin = len(keta)
n_ketam = len(ketam)

# Two-Proportion Z-Test
count = [dead_ketamin, dead_ketam]
nobs = [n_ketamin, n_ketam]

stat, pval = proportions_ztest(count, nobs)

print("Z-statistic:", stat)
print("p-value:", pval)


# Statistischer Test: Ketamin(Lara) vs Tricain
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

tricain = pd.read_csv( "A:\\shared\\iyorulmaz\\tricaine.csv", delimiter=";")

ketam = pd.read_csv( "A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv", delimiter=";")

# Nur Recordings ab 7
tricain = tricain[tricain["recording"] > 6]
ketam = ketam[ketam["recording"] > 6]

# Anzahl tote Fische
dead_tricain = (tricain["dead_next_day"] == 1).sum()
dead_ketam = (ketam["dead_next_day"] == 1).sum()

# Gesamtzahl der Fische
n_tricain = len(tricain)
n_ketam = len(ketam)

# Two-Proportion Z-Test
count = [dead_tricain, dead_ketam]
nobs = [n_tricain, n_ketam]

stat, pval = proportions_ztest(count, nobs)

print("Z-statistic:", stat)
print("p-value:", pval)

# Statistischer Test: Ketamin(Lara) vs Control
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

control = pd.read_csv( "A:\\shared\\iyorulmaz\\natalie_marius_ohneketa.csv", delimiter=";")

ketam = pd.read_csv( "A:\\shared\\iyorulmaz\\from_natalie\\lara_ullmann_recordings\\ketamine_shock_screening_results.csv", delimiter=";")

# Nur Recordings ab 7
control = control[control["recording"] > 6]
ketam = ketam[ketam["recording"] > 6]

# Anzahl tote Fische
dead_control = (control["dead_next_day"] == 1).sum()
dead_ketam = (ketam["dead_next_day"] == 1).sum()

# Gesamtzahl der Fische
n_control = len(control)
n_ketam = len(ketam)

# Two-Proportion Z-Test
count = [dead_control, dead_ketam]
nobs = [n_control, n_ketam]

stat, pval = proportions_ztest(count, nobs)

print("Z-statistic:", stat)
print("p-value:", pval)

# Statistischer Test: Tricaine vs Control
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

control = pd.read_csv( "A:\\shared\\iyorulmaz\\natalie_marius_ohneketa.csv", delimiter=";")

tricain = pd.read_csv( "A:\\shared\\iyorulmaz\\tricaine.csv", delimiter=";")

# Nur Recordings ab 7
control = control[control["recording"] > 6]
tricain = tricain[tricain["recording"] > 6]

# Anzahl tote Fische
dead_control = (control["dead_next_day"] == 1).sum()
dead_tricain = (tricain["dead_next_day"] == 1).sum()

# Gesamtzahl der Fische
n_control = len(control)
n_tricain = len(tricain)

# Two-Proportion Z-Test
count = [dead_control, dead_tricain]
nobs = [n_control, n_tricain]

stat, pval = proportions_ztest(count, nobs)

print("Z-statistic:", stat)
print("p-value:", pval)

#Bonferroni
import numpy as np

# Example p-values from multiple tests
p_values = np.array([0.000083, 0.64, 0.64, 0.87, 0.05, 0.00089])
alpha = 0.05  # Desired significance level
m = len(p_values)  # Number of tests

# Bonferroni-corrected significance level
alpha_bonferroni = alpha / m

# Identify significant results
significant = p_values < alpha_bonferroni

print("Bonferroni-Corrected Significance Level:", alpha_bonferroni)
print("Significant Tests:", significant)